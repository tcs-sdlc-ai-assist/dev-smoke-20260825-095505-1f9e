"""Manage workspace-scoped conversation persistence."""

from app.core.repository import InMemoryRepository
from app.modules.conversation.models import Conversation, ConversationMessage


class ConversationService:
    """Apply ownership and workspace boundaries to conversations."""

    def __init__(self, repository: InMemoryRepository) -> None:
        """Bind the persistence repository.

        Args:
            repository: Repository used for conversation records.
        """
        self._repository = repository

    async def get_or_create(self, workspace_id: str, user_id: str, conversation_id: str | None, question: str) -> Conversation:
        """Resolve an owned conversation or create one from the first question.

        Args:
            workspace_id: Authorized workspace identifier.
            user_id: Requesting identity.
            conversation_id: Optional existing conversation identifier.
            question: First question used to title a new conversation.

        Returns:
            An owned workspace conversation.

        Raises:
            ValueError: If the requested conversation is inaccessible.
        """
        if conversation_id:
            conversation = await self._repository.get_conversation(conversation_id, workspace_id, user_id)
            if conversation is None:
                raise ValueError("Conversation not found")
            return conversation
        return await self._repository.create_conversation(workspace_id, user_id, question[:80])

    async def list(self, workspace_id: str, user_id: str) -> list[Conversation]:
        """List conversations visible to their creator in a workspace.

        Args:
            workspace_id: Authorized workspace identifier.
            user_id: Requesting identity.

        Returns:
            Conversations ordered by recent activity.
        """
        return await self._repository.list_conversations(workspace_id, user_id)

    async def get(self, conversation_id: str, workspace_id: str, user_id: str) -> Conversation | None:
        """Read one conversation constrained by workspace and owner.

        Args:
            conversation_id: Conversation identifier.
            workspace_id: Authorized workspace identifier.
            user_id: Requesting identity.

        Returns:
            The conversation when visible, otherwise None.
        """
        return await self._repository.get_conversation(conversation_id, workspace_id, user_id)

    async def delete(self, conversation_id: str, workspace_id: str, user_id: str) -> bool:
        """Delete one owned workspace conversation.

        Args:
            conversation_id: Conversation identifier.
            workspace_id: Authorized workspace identifier.
            user_id: Requesting identity.

        Returns:
            True when a conversation was removed.
        """
        return await self._repository.delete_conversation(conversation_id, workspace_id, user_id)

    async def add_message(self, conversation_id: str, role: str, content: str, citations: list | None = None) -> ConversationMessage:
        """Append one persisted turn to a conversation.

        Args:
            conversation_id: Conversation identifier.
            role: User or assistant role value.
            content: Message text.
            citations: Optional assistant evidence citations.

        Returns:
            Persisted message record.
        """
        return await self._repository.add_message(conversation_id, role, content, citations or [])
