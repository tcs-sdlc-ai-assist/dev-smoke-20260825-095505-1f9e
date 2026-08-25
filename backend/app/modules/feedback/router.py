"""Expose message-feedback HTTP endpoint."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.core.deps import get_repository, require_workspace_member
from app.core.repository import InMemoryRepository
from app.core.security import get_current_user_id
from app.modules.conversation.models import FeedbackRequest, MessageFeedback
from app.modules.feedback.service import FeedbackService

router = APIRouter(prefix="/api/v1/messages", tags=["feedback"])


def get_feedback_service(repo: Annotated[InMemoryRepository, Depends(get_repository)]) -> FeedbackService:
    """Build a feedback service for one request.

    Args:
        repo: Request persistence repository.

    Returns:
        Feedback service bound to repository storage.
    """
    return FeedbackService(repo)


@router.post("/{message_id}/feedback", response_model=MessageFeedback, status_code=status.HTTP_201_CREATED)
async def submit_feedback(
    message_id: str,
    request: FeedbackRequest,
    workspace_id: Annotated[str, Query(min_length=1)],
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
    service: Annotated[FeedbackService, Depends(get_feedback_service)],
) -> MessageFeedback:
    """Save feedback for a workspace assistant message.

    Args:
        message_id: Assistant message identifier.
        request: Feedback payload.
        workspace_id: Authorized workspace identifier.
        user_id: Requesting identity.
        repo: Request persistence repository.
        service: Feedback application service.

    Returns:
        Persisted feedback record.

    Raises:
        HTTPException: If the target message is inaccessible.
    """
    await require_workspace_member(workspace_id, user_id, repo)
    feedback = await service.create(message_id, workspace_id, user_id, request)
    if feedback is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Assistant message not found")
    return feedback
