"""Provide local in-memory persistence for workspace records."""

from collections import defaultdict
from datetime import datetime, timezone
from uuid import uuid4

from app.modules.workspace.models import Workspace, WorkspaceMember, WorkspaceRole


class InMemoryRepository:
    """Store workspace records for the lifetime of the application process."""

    def __init__(self) -> None:
        """Initialize empty workspace and membership collections."""
        self._workspaces: dict[str, Workspace] = {}
        self._memberships: dict[str, dict[str, WorkspaceRole]] = defaultdict(dict)

    async def create_workspace(self, name: str, owner_id: str) -> Workspace:
        """Persist a workspace and its creator as owner.

        Args:
            name: Validated workspace name.
            owner_id: Identity that owns the new workspace.

        Returns:
            The new workspace.
        """
        workspace = Workspace(
            id=str(uuid4()), name=name.strip(), owner_id=owner_id,
            created_at=datetime.now(timezone.utc),
        )
        self._workspaces[workspace.id] = workspace
        self._memberships[workspace.id][owner_id] = WorkspaceRole.OWNER
        return workspace

    async def list_workspaces(self, user_id: str) -> list[Workspace]:
        """List workspaces to which an identity belongs.

        Args:
            user_id: Identity whose memberships should be queried.

        Returns:
            Workspaces ordered newest first.
        """
        return sorted(
            [workspace for workspace in self._workspaces.values() if user_id in self._memberships[workspace.id]],
            key=lambda workspace: workspace.created_at,
            reverse=True,
        )

    async def get_workspace(self, workspace_id: str) -> Workspace | None:
        """Find a workspace by identifier.

        Args:
            workspace_id: Workspace identifier to look up.

        Returns:
            The workspace when it exists, otherwise None.
        """
        return self._workspaces.get(workspace_id)

    async def get_role(self, workspace_id: str, user_id: str) -> WorkspaceRole | None:
        """Read one identity's role within a workspace.

        Args:
            workspace_id: Workspace identifier.
            user_id: Identity to look up.

        Returns:
            The member role when assigned, otherwise None.
        """
        return self._memberships.get(workspace_id, {}).get(user_id)

    async def list_members(self, workspace_id: str) -> list[WorkspaceMember]:
        """List workspace members in a stable identity order.

        Args:
            workspace_id: Workspace identifier.

        Returns:
            Membership DTOs for the workspace.
        """
        return [WorkspaceMember(user_id=user_id, role=role) for user_id, role in sorted(self._memberships[workspace_id].items())]

    async def set_member(self, workspace_id: str, user_id: str, role: WorkspaceRole) -> WorkspaceMember:
        """Create or update a member role.

        Args:
            workspace_id: Workspace identifier.
            user_id: Identity to assign.
            role: Role to persist.

        Returns:
            The saved member DTO.
        """
        self._memberships[workspace_id][user_id] = role
        return WorkspaceMember(user_id=user_id, role=role)

    async def remove_member(self, workspace_id: str, user_id: str) -> bool:
        """Remove a non-owner membership.

        Args:
            workspace_id: Workspace identifier.
            user_id: Identity to remove.

        Returns:
            True when a membership was removed.
        """
        return self._memberships.get(workspace_id, {}).pop(user_id, None) is not None


repository = InMemoryRepository()
