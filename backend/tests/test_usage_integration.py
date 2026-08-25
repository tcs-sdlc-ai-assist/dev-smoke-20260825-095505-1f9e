"""Test usage aggregation across document ingestion and grounded queries."""

import pytest
from httpx import ASGITransport, AsyncClient

from app.core.repository import repository
from app.modules.document.storage import storage
from app.main import create_app


@pytest.fixture(autouse=True)
def reset_state() -> None:
    """Reset local persistence between integration cases."""
    repository._workspaces.clear(); repository._memberships.clear(); repository._documents.clear(); repository._chunks.clear(); repository._conversations.clear(); repository._messages.clear(); repository._feedback.clear(); storage._objects.clear()


@pytest.mark.asyncio
async def test_usage_consumes_document_and_query_activity() -> None:
    """Aggregate records produced by the workspace, document, and query features."""
    async with AsyncClient(transport=ASGITransport(app=create_app()), base_url="http://test") as client:
        headers = {"X-User-Id": "owner"}
        workspace = (await client.post("/api/v1/workspaces", json={"name": "Metrics"}, headers=headers)).json()
        workspace_id = workspace["id"]
        upload = await client.post(f"/api/v1/documents?workspace_id={workspace_id}", files={"file": ("facts.txt", b"The launch is April 12.", "text/plain")}, headers=headers)
        assert upload.status_code == 201
        query = await client.post("/api/v1/query", json={"workspace_id": workspace_id, "question": "When is launch?"}, headers=headers)
        assert query.status_code == 200
        usage = await client.get(f"/api/v1/workspaces/{workspace_id}/usage", headers=headers)
        assert usage.status_code == 200
        assert usage.json()["readyDocumentCount"] == 1
        assert usage.json()["queryCount"] == 1
        assert usage.json()["embeddingTokens"] > 0
        assert (await client.get(f"/api/v1/workspaces/{workspace_id}/usage", headers={"X-User-Id": "other"})).status_code == 404
