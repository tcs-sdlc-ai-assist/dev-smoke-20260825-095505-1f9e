"""Expose workspace and membership HTTP endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, Response, status

from app.core.deps import get_repository, require_workspace_member, require_workspace_owner
from app.core.repository import InMemoryRepository
from app.core.security import get_current_user_id
from app.modules.workspace.models import MemberRoleUpdate, MemberUpsert, Workspace, WorkspaceCreate, WorkspaceMember
from app.modules.workspace.service import WorkspaceService

router = APIRouter(prefix="/api/v1/workspaces", tags=["workspaces"])


def get_workspace_service(repo: Annotated[InMemoryRepository, Depends(get_repository)]) -> WorkspaceService:
    """Build a workspace service for a request.

    Args:
        repo: Request repository dependency.

    Returns:
        A workspace service bound to the repository.
    """
    return WorkspaceService(repo)


@router.post("", response_model=Workspace, status_code=status.HTTP_201_CREATED)
async def create_workspace(
    request: WorkspaceCreate,
    user_id: Annotated[str, Depends(get_current_user_id)],
    service: Annotated[WorkspaceService, Depends(get_workspace_service)],
) -> Workspace:
    """Create a workspace for the current user.

    Args:
        request: Workspace creation data.
        user_id: Current user identity.
        service: Workspace application service.

    Returns:
        The created workspace.
    """
    return await service.create(request.name, user_id)


@router.get("", response_model=list[Workspace])
async def list_workspaces(
    user_id: Annotated[str, Depends(get_current_user_id)],
    service: Annotated[WorkspaceService, Depends(get_workspace_service)],
) -> list[Workspace]:
    """List workspaces available to the current user.

    Args:
        user_id: Current user identity.
        service: Workspace application service.

    Returns:
        Workspaces available to the requester.
    """
    return await service.list_for_user(user_id)


@router.get("/{workspace_id}/members", response_model=list[WorkspaceMember])
async def list_members(
    workspace: Annotated[Workspace, Depends(require_workspace_member)],
    service: Annotated[WorkspaceService, Depends(get_workspace_service)],
) -> list[WorkspaceMember]:
    """List members for a workspace the requester belongs to.

    Args:
        workspace: Authorized workspace.
        service: Workspace application service.

    Returns:
        Workspace members.
    """
    return await service.list_members(workspace.id)


@router.post("/{workspace_id}/members", response_model=WorkspaceMember, status_code=status.HTTP_201_CREATED)
async def add_member(
    request: MemberUpsert,
    workspace: Annotated[Workspace, Depends(require_workspace_owner)],
    service: Annotated[WorkspaceService, Depends(get_workspace_service)],
) -> WorkspaceMember:
    """Add a member to an owned workspace.

    Args:
        request: Requested membership data.
        workspace: Workspace owned by requester.
        service: Workspace application service.

    Returns:
        The saved member.
    """
    return await service.upsert_member(workspace, request)


@router.patch("/{workspace_id}/members/{member_user_id}", response_model=WorkspaceMember)
async def update_member(
    member_user_id: str,
    request: MemberRoleUpdate,
    workspace: Annotated[Workspace, Depends(require_workspace_owner)],
    service: Annotated[WorkspaceService, Depends(get_workspace_service)],
) -> WorkspaceMember:
    """Change a member role in an owned workspace.

    Args:
        member_user_id: Member whose role should change.
        request: New member role.
        workspace: Workspace owned by requester.
        service: Workspace application service.

    Returns:
        The updated member.
    """
    return await service.upsert_member(workspace, MemberUpsert(user_id=member_user_id, role=request.role))


@router.delete("/{workspace_id}/members/{member_user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_member(
    member_user_id: str,
    workspace: Annotated[Workspace, Depends(require_workspace_owner)],
    service: Annotated[WorkspaceService, Depends(get_workspace_service)],
) -> Response:
    """Remove a member from an owned workspace.

    Args:
        member_user_id: Member identity to remove.
        workspace: Workspace owned by requester.
        service: Workspace application service.

    Returns:
        An empty successful response.
    """
    await service.remove_member(workspace, member_user_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
