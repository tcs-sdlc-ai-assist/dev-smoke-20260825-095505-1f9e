"""Persist feedback for assistant responses."""

from app.core.repository import InMemoryRepository
from app.modules.conversation.models import FeedbackRequest, MessageFeedback


class FeedbackService:
    """Validate message ownership before recording feedback."""

    def __init__(self, repository: InMemoryRepository) -> None:
        """Bind persistence dependency.

        Args:
            repository: Repository used for messages and feedback.
        """
        self._repository = repository

    async def create(self, message_id: str, workspace_id: str, user_id: str, request: FeedbackRequest) -> MessageFeedback | None:
        """Record feedback only for an assistant message in the workspace.

        Args:
            message_id: Assistant message identifier.
            workspace_id: Authorized workspace identifier.
            user_id: Requesting identity.
            request: Validated feedback payload.

        Returns:
            Saved feedback, or None when the message is inaccessible.
        """
        message = await self._repository.get_message(message_id, workspace_id)
        if message is None or message.role.value != "assistant":
            return None
        return await self._repository.create_feedback(message_id, workspace_id, user_id, request.rating, request.comment)
