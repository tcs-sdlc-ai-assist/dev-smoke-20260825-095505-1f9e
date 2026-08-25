"""Test workspace HTTP behavior and membership ownership safeguards."""

import pytest
from httpx import ASGITransport, AsyncClient

from app.core.repository import repository
from app.main import create_app


@pytest.fixture(autouse=True)
def reset_repository() -> None:
    """Reset process-local state before every test."""
    repository._workspaces.clear()
    repository._memberships.clear()


@pytest.mark.asyncio
async def test_health_and_workspace_creation_listing() -> None:
    """Create a workspace and show it only to its owner."""
    async with AsyncClient(transport=ASGITransport(app=create_app()), base_url="http://test") as client:
        assert (await client.get("/api/health")).json() == {"status": "ok"}
        created = await client.post("/api/v1/workspaces", json={"name": "Research notes"})
        assert created.status_code == 201
        workspace = created.json()
        assert workspace["owner_id"] == "demo-user"
        assert (await client.get("/api/v1/workspaces")).json()[0]["id"] == workspace["id"]
        assert (await client.get("/api/v1/workspaces", headers={"X-User-Id": "other"})).json() == []


@pytest.mark.asyncio
async def test_member_management_requires_owner() -> None:
    """Allow owners to manage members and reject member mutations."""
    async with AsyncClient(transport=ASGITransport(app=create_app()), base_url="http://test") as client:
        workspace = (await client.post("/api/v1/workspaces", json={"name": "Team"}, headers={"X-User-Id": "owner"})).json()
        workspace_id = workspace["id"]
        added = await client.post(f"/api/v1/workspaces/{workspace_id}/members", json={"user_id": "member", "role": "member"}, headers={"X-User-Id": "owner"})
        assert added.status_code == 201
        assert (await client.get(f"/api/v1/workspaces/{workspace_id}/members", headers={"X-User-Id": "member"})).status_code == 200
        denied = await client.patch(f"/api/v1/workspaces/{workspace_id}/members/member", json={"role": "member"}, headers={"X-User-Id": "member"})
        assert denied.status_code == 403
        assert (await client.delete(f"/api/v1/workspaces/{workspace_id}/members/member", headers={"X-User-Id": "owner"})).status_code == 204


@pytest.mark.asyncio
async def test_owner_and_invalid_requests_are_protected() -> None:
    """Reject owner role changes, owner deletion, and malformed workspaces."""
    async with AsyncClient(transport=ASGITransport(app=create_app()), base_url="http://test") as client:
        assert (await client.post("/api/v1/workspaces", json={"name": "   "})).status_code == 422
        workspace = (await client.post("/api/v1/workspaces", json={"name": "Private"})).json()
        workspace_id = workspace["id"]
        assert (await client.post(f"/api/v1/workspaces/{workspace_id}/members", json={"user_id": "someone", "role": "owner"})).status_code == 422
        assert (await client.delete(f"/api/v1/workspaces/{workspace_id}/members/demo-user")).status_code == 422
        assert (await client.get("/api/v1/workspaces/missing/members")).status_code == 404
