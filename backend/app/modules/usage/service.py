"""Aggregate workspace activity into usage metrics."""

from app.core.repository import InMemoryRepository


class UsageService:
    """Calculate local usage summaries from persisted workspace activity."""

    def __init__(self, repository: InMemoryRepository) -> None:
        """Bind the service to a workspace repository.

        Args:
            repository: Persistence source for documents and conversations.
        """
        self._repository = repository

    async def summarize(self, workspace_id: str) -> dict[str, int | float]:
        """Return aggregate document and query metrics for a workspace.

        Args:
            workspace_id: Authorized workspace identifier.

        Returns:
            A stable usage metrics payload.
        """
        documents = await self._repository.list_documents(workspace_id, None, 1, 1000)
        conversations = [item for item in self._repository._conversations.values() if item.workspace_id == workspace_id]
        messages = [message for message in self._repository._messages.values() if message.conversation_id in {item.id for item in conversations}]
        queries = [message for message in messages if message.role.value == "user"]
        completion_tokens = sum(len(message.content.split()) for message in messages if message.role.value == "assistant")
        embedding_tokens = sum(len(chunk.text.split()) for document in documents for chunk in self._repository._chunks.get(document.id, []))
        return {
            "documentCount": len(documents),
            "readyDocumentCount": sum(document.status.value == "ready" for document in documents),
            "queryCount": len(queries),
            "promptTokens": sum(len(message.content.split()) for message in queries),
            "completionTokens": completion_tokens,
            "embeddingTokens": embedding_tokens,
            "costEstimateUsd": 0.0,
        }
