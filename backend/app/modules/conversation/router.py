"""Expose workspace-scoped conversation HTTP endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status

from app.core.deps import get_repository, require_workspace_member
from app.core.repository import InMemoryRepository
from app.core.security import get_current_user_id
from app.modules.conversation.models import Conversation
from app.modules.conversation.service import ConversationService

router = APIRouter(prefix="/api/v1/conversations", tags=["conversations"])


def get_conversation_service(repo: Annotated[InMemoryRepository, Depends(get_repository)]) -> ConversationService:
    """Build a conversation service for one request.

    Args:
        repo: Request persistence repository.

    Returns:
        Conversation service bound to repository storage.
    """
    return ConversationService(repo)


@router.get("", response_model=list[Conversation])
async def list_conversations(
    workspace_id: Annotated[str, Query(min_length=1)],
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
    service: Annotated[ConversationService, Depends(get_conversation_service)],
) -> list[Conversation]:
    """List the requester's conversations for a workspace.

    Args:
        workspace_id: Workspace identifier to query.
        user_id: Requesting identity.
        repo: Request persistence repository.
        service: Conversation application service.

    Returns:
        Visible conversations.
    """
    await require_workspace_member(workspace_id, user_id, repo)
    return await service.list(workspace_id, user_id)


@router.get("/{conversation_id}", response_model=Conversation)
async def get_conversation(
    conversation_id: str,
    workspace_id: Annotated[str, Query(min_length=1)],
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
    service: Annotated[ConversationService, Depends(get_conversation_service)],
) -> Conversation:
    """Read one owned conversation.

    Args:
        conversation_id: Conversation identifier.
        workspace_id: Workspace identifier to query.
        user_id: Requesting identity.
        repo: Request persistence repository.
        service: Conversation application service.

    Returns:
        Conversation detail including messages.

    Raises:
        HTTPException: If the conversation is inaccessible.
    """
    await require_workspace_member(workspace_id, user_id, repo)
    conversation = await service.get(conversation_id, workspace_id, user_id)
    if conversation is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found")
    return conversation


@router.delete("/{conversation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_conversation(
    conversation_id: str,
    workspace_id: Annotated[str, Query(min_length=1)],
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
    service: Annotated[ConversationService, Depends(get_conversation_service)],
) -> Response:
    """Delete one owned conversation.

    Args:
        conversation_id: Conversation identifier.
        workspace_id: Workspace identifier to query.
        user_id: Requesting identity.
        repo: Request persistence repository.
        service: Conversation application service.

    Returns:
        Empty success response.

    Raises:
        HTTPException: If the conversation is inaccessible.
    """
    await require_workspace_member(workspace_id, user_id, repo)
    if not await service.delete(conversation_id, workspace_id, user_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
