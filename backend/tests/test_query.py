"""Test grounded query SSE behavior, abstention, and tenant isolation."""

import json

import pytest
from httpx import ASGITransport, AsyncClient

from app.core.repository import repository
from app.modules.document.storage import storage
from app.main import create_app


@pytest.fixture(autouse=True)
def reset_repository() -> None:
    """Clear process-local state before every query test."""
    repository._workspaces.clear()
    repository._memberships.clear()
    repository._documents.clear()
    repository._chunks.clear()
    repository._conversations.clear()
    repository._messages.clear()
    repository._feedback.clear()
    storage._objects.clear()


async def create_workspace(client: AsyncClient, name: str, user_id: str) -> str:
    """Create a workspace for a test identity.

    Args:
        client: In-process HTTP client.
        name: Workspace display name.
        user_id: Owning test identity.

    Returns:
        Created workspace identifier.
    """
    response = await client.post("/api/v1/workspaces", json={"name": name}, headers={"X-User-Id": user_id})
    assert response.status_code == 201
    return response.json()["id"]


async def upload_text(client: AsyncClient, workspace_id: str, user_id: str, filename: str, text: str) -> str:
    """Upload ready text evidence and return its document identifier.

    Args:
        client: In-process HTTP client.
        workspace_id: Workspace receiving the source.
        user_id: Owning test identity.
        filename: Source filename.
        text: Searchable source text.

    Returns:
        Created document identifier.
    """
    response = await client.post(f"/api/v1/documents?workspace_id={workspace_id}", files={"file": (filename, text.encode(), "text/plain")}, headers={"X-User-Id": user_id})
    assert response.status_code == 201
    return response.json()["id"]


def parse_events(body: str) -> list[tuple[str, dict[str, object]]]:
    """Parse complete SSE frames from a test response body.

    Args:
        body: UTF-8 server-sent event stream body.

    Returns:
        Event names paired with decoded JSON payloads.
    """
    events: list[tuple[str, dict[str, object]]] = []
    for frame in body.strip().split("\n\n"):
        lines = frame.splitlines()
        events.append((lines[0].removeprefix("event: "), json.loads(lines[1].removeprefix("data: "))))
    return events


@pytest.mark.asyncio
async def test_query_streams_grounded_answer_citations_and_persists_turns() -> None:
    """Return deterministic evidence text, citations, and persisted messages."""
    async with AsyncClient(transport=ASGITransport(app=create_app()), base_url="http://test") as client:
        workspace_id = await create_workspace(client, "Research", "owner")
        document_id = await upload_text(client, workspace_id, "owner", "facts.txt", "The launch date is April 12.")
        response = await client.post("/api/v1/query", json={"workspace_id": workspace_id, "question": "What is the launch date?", "document_ids": [document_id]}, headers={"X-User-Id": "owner"})
        assert response.status_code == 200
        assert response.headers["content-type"].startswith("text/event-stream")
        events = parse_events(response.text)
        assert [name for name, _ in events] == ["token", "token", "token", "token", "token", "token", "citations", "done"]
        assert "".join(payload["text"] for name, payload in events if name == "token") == "The launch date is April 12."
        citations = next(payload["items"] for name, payload in events if name == "citations")
        assert citations[0]["document_id"] == document_id
        conversation_id = next(payload["conversation_id"] for name, payload in events if name == "done")
        conversation = await client.get(f"/api/v1/conversations/{conversation_id}?workspace_id={workspace_id}", headers={"X-User-Id": "owner"})
        assert [message["role"] for message in conversation.json()["messages"]] == ["user", "assistant"]
        feedback = await client.post(f"/api/v1/messages/{conversation.json()['messages'][1]['id']}/feedback?workspace_id={workspace_id}", json={"rating": 1}, headers={"X-User-Id": "owner"})
        assert feedback.status_code == 201


@pytest.mark.asyncio
async def test_query_abstains_when_workspace_has_no_relevant_evidence() -> None:
    """Emit the fixed abstention response and no citations without evidence."""
    async with AsyncClient(transport=ASGITransport(app=create_app()), base_url="http://test") as client:
        workspace_id = await create_workspace(client, "Empty", "owner")
        response = await client.post("/api/v1/query", json={"workspace_id": workspace_id, "question": "What is the launch date?"}, headers={"X-User-Id": "owner"})
        events = parse_events(response.text)
        assert "".join(payload["text"] for name, payload in events if name == "token") == "I don't have enough evidence in this workspace to answer that question."
        assert [name for name, _ in events][-1] == "done"
        assert "citations" not in [name for name, _ in events]


@pytest.mark.asyncio
async def test_query_never_retrieves_other_tenant_chunks_or_conversations() -> None:
    """Keep source retrieval and conversation access inside workspace boundaries."""
    async with AsyncClient(transport=ASGITransport(app=create_app()), base_url="http://test") as client:
        owner_workspace = await create_workspace(client, "Owner", "owner")
        other_workspace = await create_workspace(client, "Other", "other")
        other_document = await upload_text(client, other_workspace, "other", "secret.txt", "The secret launch date is December 30.")
        response = await client.post("/api/v1/query", json={"workspace_id": owner_workspace, "question": "What is the secret launch date?", "document_ids": [other_document]}, headers={"X-User-Id": "owner"})
        events = parse_events(response.text)
        answer = "".join(payload["text"] for name, payload in events if name == "token")
        assert "December 30" not in answer
        assert "I don't have enough evidence" in answer
        denied = await client.post("/api/v1/query", json={"workspace_id": owner_workspace, "question": "Anything?"}, headers={"X-User-Id": "other"})
        assert denied.status_code == 404
