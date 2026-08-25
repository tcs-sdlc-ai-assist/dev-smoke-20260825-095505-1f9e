"""Provide reusable workspace authorization dependencies."""

from typing import Annotated

from fastapi import Depends, HTTPException, Path, status

from app.core.repository import InMemoryRepository, repository
from app.core.security import get_current_user_id
from app.modules.workspace.models import Workspace, WorkspaceRole


async def get_repository() -> InMemoryRepository:
    """Return the process-local persistence repository.

    Returns:
        The shared in-memory repository.
    """
    return repository


async def require_workspace_member(
    workspace_id: Annotated[str, Path()],
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
) -> Workspace:
    """Require that the requester belongs to the specified workspace.

    Args:
        workspace_id: Workspace identity extracted from the route.
        user_id: Resolved requester identity.
        repo: Repository used to resolve membership.

    Returns:
        The authorized workspace.

    Raises:
        HTTPException: If the workspace is absent or requester is not a member.
    """
    workspace = await repo.get_workspace(workspace_id)
    if workspace is None or await repo.get_role(workspace_id, user_id) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found")
    return workspace


async def require_workspace_owner(
    workspace: Annotated[Workspace, Depends(require_workspace_member)],
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
) -> Workspace:
    """Require that the requester owns the specified workspace.

    Args:
        workspace: Workspace already authorized for membership.
        user_id: Resolved requester identity.
        repo: Repository used to resolve the role.

    Returns:
        The workspace when the requester is its owner.

    Raises:
        HTTPException: If the requester is not the workspace owner.
    """
    if await repo.get_role(workspace.id, user_id) is not WorkspaceRole.OWNER:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only workspace owners can manage members")
    return workspace
