"""Apply workspace membership rules."""

from fastapi import HTTPException, status

from app.core.repository import InMemoryRepository
from app.modules.workspace.models import MemberUpsert, Workspace, WorkspaceMember, WorkspaceRole


class WorkspaceService:
    """Coordinate workspace storage with ownership safeguards."""

    def __init__(self, repository: InMemoryRepository) -> None:
        """Bind the service to a persistence repository.

        Args:
            repository: Repository holding workspace records.
        """
        self._repository = repository

    async def create(self, name: str, owner_id: str) -> Workspace:
        """Create a workspace owned by the requester.

        Args:
            name: Validated workspace name.
            owner_id: Requester identity.

        Returns:
            The created workspace.
        """
        return await self._repository.create_workspace(name, owner_id)

    async def list_for_user(self, user_id: str) -> list[Workspace]:
        """List workspaces visible to an identity.

        Args:
            user_id: Requester identity.

        Returns:
            Visible workspaces.
        """
        return await self._repository.list_workspaces(user_id)

    async def list_members(self, workspace_id: str) -> list[WorkspaceMember]:
        """List a workspace's members.

        Args:
            workspace_id: Workspace identifier.

        Returns:
            Member records.
        """
        return await self._repository.list_members(workspace_id)

    async def upsert_member(self, workspace: Workspace, request: MemberUpsert) -> WorkspaceMember:
        """Invite a member or update their non-owner role.

        Args:
            workspace: Workspace validated as owned by the requester.
            request: Requested member identity and role.

        Returns:
            The saved member.

        Raises:
            HTTPException: If the operation attempts to alter the owner.
        """
        if request.user_id == workspace.owner_id or request.role is WorkspaceRole.OWNER:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="The owner role cannot be changed")
        return await self._repository.set_member(workspace.id, request.user_id, request.role)

    async def remove_member(self, workspace: Workspace, user_id: str) -> None:
        """Remove a non-owner member from an owned workspace.

        Args:
            workspace: Workspace validated as owned by the requester.
            user_id: Member identity to remove.

        Raises:
            HTTPException: If attempting to remove the owner or absent member.
        """
        if user_id == workspace.owner_id:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="The workspace owner cannot be removed")
        if not await self._repository.remove_member(workspace.id, user_id):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Member not found")
