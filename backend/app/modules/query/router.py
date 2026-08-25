"""Expose the workspace-grounded SSE query endpoint."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse

from app.core.deps import get_repository, require_workspace_member
from app.core.repository import InMemoryRepository
from app.core.security import get_current_user_id
from app.modules.conversation.models import QueryRequest
from app.modules.conversation.service import ConversationService
from app.modules.query.orchestrator import QueryOrchestrator
from app.modules.query.retriever import WorkspaceRetriever
from app.providers.embedding_provider import DeterministicEmbeddingProvider
from app.providers.llm_provider import DeterministicLLMProvider

router = APIRouter(prefix="/api/v1/query", tags=["query"])


def get_orchestrator(repo: Annotated[InMemoryRepository, Depends(get_repository)]) -> QueryOrchestrator:
    """Build a deterministic grounded query orchestrator.

    Args:
        repo: Request persistence repository.

    Returns:
        Orchestrator configured with local providers.
    """
    return QueryOrchestrator(ConversationService(repo), WorkspaceRetriever(repo, DeterministicEmbeddingProvider()), DeterministicLLMProvider())


@router.post("")
async def query_workspace(
    request: QueryRequest,
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
    orchestrator: Annotated[QueryOrchestrator, Depends(get_orchestrator)],
) -> StreamingResponse:
    """Stream a grounded answer for a workspace question.

    Args:
        request: Workspace query payload.
        user_id: Requesting identity.
        repo: Request persistence repository.
        orchestrator: Grounded query application service.

    Returns:
        Server-sent token, citation, and completion events.

    Raises:
        HTTPException: If workspace membership or conversation access is absent.
    """
    await require_workspace_member(request.workspace_id, user_id, repo)
    if request.conversation_id and await repo.get_conversation(request.conversation_id, request.workspace_id, user_id) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found")
    return StreamingResponse(orchestrator.stream(request, user_id), media_type="text/event-stream", headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})
