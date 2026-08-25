"""Coordinate retrieval, grounded streaming, and message persistence."""

import json
from collections.abc import AsyncIterator

from app.modules.conversation.models import QueryRequest
from app.modules.conversation.service import ConversationService
from app.modules.query.citation_mapper import map_citations
from app.modules.query.prompt_builder import build_grounded_prompt
from app.modules.query.retriever import WorkspaceRetriever
from app.providers.llm_provider import LLMProvider

ABSTENTION = "I don't have enough evidence in this workspace to answer that question."


def sse_event(event: str, payload: object) -> str:
    """Encode one server-sent event frame.

    Args:
        event: SSE event name.
        payload: JSON-serializable event payload.

    Returns:
        Complete SSE frame.
    """
    return f"event: {event}\ndata: {json.dumps(payload)}\n\n"


class QueryOrchestrator:
    """Generate auditable answers from workspace-only evidence."""

    def __init__(self, conversations: ConversationService, retriever: WorkspaceRetriever, provider: LLMProvider) -> None:
        """Bind query collaboration services.

        Args:
            conversations: Conversation persistence service.
            retriever: Workspace-filtered chunk retriever.
            provider: Streaming answer provider.
        """
        self._conversations = conversations
        self._retriever = retriever
        self._provider = provider

    async def stream(self, request: QueryRequest, user_id: str) -> AsyncIterator[str]:
        """Persist a query and stream tokens, citations, and completion.

        Args:
            request: Validated grounded-query input.
            user_id: Authorized requester identity.

        Yields:
            Token, citation, and done SSE frames.

        Raises:
            ValueError: If an existing conversation is inaccessible.
        """
        conversation = await self._conversations.get_or_create(request.workspace_id, user_id, request.conversation_id, request.question)
        await self._conversations.add_message(conversation.id, "user", request.question)
        chunks = await self._retriever.retrieve(request.workspace_id, request.question, request.document_ids)
        citations = map_citations(chunks, self._retriever._repository._documents)
        answer = ABSTENTION if not chunks else chunks[0].text.strip()
        prompt = build_grounded_prompt(request.question, chunks)
        streamed = ""
        async for token in self._provider.stream(prompt, answer):
            streamed += token
            yield sse_event("token", {"text": token})
        assistant_message = await self._conversations.add_message(conversation.id, "assistant", streamed, citations)
        if citations:
            yield sse_event("citations", {"items": [citation.model_dump() for citation in citations]})
        yield sse_event("done", {"conversation_id": conversation.id, "message_id": assistant_message.id})
