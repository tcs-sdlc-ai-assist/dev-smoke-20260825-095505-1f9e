"""Test document ingestion HTTP behavior, failures, and tenant isolation."""

import pytest
from httpx import ASGITransport, AsyncClient

from app.core.repository import repository
from app.modules.document.storage import storage
from app.main import create_app


@pytest.fixture(autouse=True)
def reset_repository() -> None:
    """Reset in-memory workspace, document, chunk, and file state."""
    repository._workspaces.clear()
    repository._memberships.clear()
    repository._documents.clear()
    repository._chunks.clear()
    storage._objects.clear()


async def create_workspace(client: AsyncClient, name: str, user_id: str) -> str:
    """Create a workspace and return its identifier.

    Args:
        client: In-process HTTP client.
        name: Workspace name to create.
        user_id: Identity that owns the workspace.

    Returns:
        Created workspace identifier.
    """
    response = await client.post("/api/v1/workspaces", json={"name": name}, headers={"X-User-Id": user_id})
    assert response.status_code == 201
    return response.json()["id"]


@pytest.mark.asyncio
async def test_upload_list_reindex_and_delete_ready_document() -> None:
    """Process a text document immediately and support its lifecycle operations."""
    async with AsyncClient(transport=ASGITransport(app=create_app()), base_url="http://test") as client:
        workspace_id = await create_workspace(client, "Research", "owner")
        upload = await client.post(f"/api/v1/documents?workspace_id={workspace_id}", files={"file": ("notes.txt", b"A reliable document with useful searchable content.", "text/plain")}, headers={"X-User-Id": "owner"})
        assert upload.status_code == 201
        document = upload.json()
        assert document["status"] == "ready"
        assert document["chunk_count"] == 1
        listed = await client.get(f"/api/v1/documents?workspace_id={workspace_id}&status=ready&page=1&size=10", headers={"X-User-Id": "owner"})
        assert listed.status_code == 200
        assert [item["id"] for item in listed.json()] == [document["id"]]
        reindexed = await client.post(f"/api/v1/documents/{document['id']}/reindex?workspace_id={workspace_id}", headers={"X-User-Id": "owner"})
        assert reindexed.status_code == 200
        assert reindexed.json()["status"] == "ready"
        assert (await client.delete(f"/api/v1/documents/{document['id']}?workspace_id={workspace_id}", headers={"X-User-Id": "owner"})).status_code == 204
        assert (await client.get(f"/api/v1/documents?workspace_id={workspace_id}", headers={"X-User-Id": "owner"})).json() == []


@pytest.mark.asyncio
async def test_document_errors_and_workspace_membership_are_enforced() -> None:
    """Reject unsupported and empty files while hiding documents across tenants."""
    async with AsyncClient(transport=ASGITransport(app=create_app()), base_url="http://test") as client:
        owner_workspace = await create_workspace(client, "Owner", "owner")
        other_workspace = await create_workspace(client, "Other", "other")
        unsupported = await client.post(f"/api/v1/documents?workspace_id={owner_workspace}", files={"file": ("scan.pdf", b"not pdf", "application/pdf")}, headers={"X-User-Id": "owner"})
        assert unsupported.status_code == 201
        assert unsupported.json()["status"] == "error"
        empty = await client.post(f"/api/v1/documents?workspace_id={owner_workspace}", files={"file": ("empty.md", b"  \n", "text/markdown")}, headers={"X-User-Id": "owner"})
        assert empty.status_code == 201
        assert empty.json()["status"] == "error"
        ready = await client.post(f"/api/v1/documents?workspace_id={owner_workspace}", files={"file": ("private.html", b"<h1>Private knowledge</h1>", "text/html")}, headers={"X-User-Id": "owner"})
        document_id = ready.json()["id"]
        assert (await client.get(f"/api/v1/documents?workspace_id={owner_workspace}", headers={"X-User-Id": "other"})).status_code == 404
        assert (await client.delete(f"/api/v1/documents/{document_id}?workspace_id={other_workspace}", headers={"X-User-Id": "other"})).status_code == 404
        assert (await client.get(f"/api/v1/documents?workspace_id={owner_workspace}&page=0", headers={"X-User-Id": "owner"})).status_code == 422
