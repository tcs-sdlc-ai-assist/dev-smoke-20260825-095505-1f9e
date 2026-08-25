"""Expose workspace usage aggregation endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.deps import get_repository, require_workspace_member
from app.core.repository import InMemoryRepository
from app.modules.workspace.models import Workspace
from app.modules.usage.service import UsageService

router = APIRouter(prefix="/api/v1/workspaces", tags=["usage"])


def get_usage_service(repo: Annotated[InMemoryRepository, Depends(get_repository)]) -> UsageService:
    """Build a usage service for the current request.

    Args:
        repo: Request persistence dependency.

    Returns:
        Usage service bound to the repository.
    """
    return UsageService(repo)


@router.get("/{workspace_id}/usage")
async def get_usage(
    workspace: Annotated[Workspace, Depends(require_workspace_member)],
    service: Annotated[UsageService, Depends(get_usage_service)],
) -> dict[str, int | float]:
    """Return usage metrics for a workspace member.

    Args:
        workspace: Authorized workspace.
        service: Usage aggregation service.

    Returns:
        Aggregated workspace usage metrics.
    """
    return await service.summarize(workspace.id)
