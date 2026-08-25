"""Retrieve relevant chunks without crossing workspace boundaries."""

import math
import re

from app.core.repository import InMemoryRepository
from app.modules.document.models import DocumentChunk
from app.providers.embedding_provider import EmbeddingProvider


class WorkspaceRetriever:
    """Rank only ready chunks belonging to an authorized workspace."""

    def __init__(self, repository: InMemoryRepository, embedder: EmbeddingProvider) -> None:
        """Bind storage and embedding dependencies.

        Args:
            repository: Repository containing indexed chunks.
            embedder: Provider used to encode query text.
        """
        self._repository = repository
        self._embedder = embedder

    async def retrieve(self, workspace_id: str, question: str, document_ids: list[str] | None = None, limit: int = 3) -> list[DocumentChunk]:
        """Return relevant chunks owned by one workspace.

        Args:
            workspace_id: Authorized workspace boundary.
            question: User query to encode and rank.
            document_ids: Optional document subset, constrained to the workspace.
            limit: Maximum number of results.

        Returns:
            Ranked workspace chunks with positive lexical relevance.
        """
        allowed_ids = set(document_ids) if document_ids is not None else None
        query_tokens = set(re.findall(r"[a-z0-9]+", question.lower()))
        query_vector = (await self._embedder.embed([question]))[0]
        candidates: list[tuple[float, DocumentChunk]] = []
        for document_id, chunks in self._repository._chunks.items():
            document = self._repository._documents.get(document_id)
            if document is None or document.workspace_id != workspace_id or document.status.value != "ready":
                continue
            if allowed_ids is not None and document_id not in allowed_ids:
                continue
            for chunk in chunks:
                tokens = set(re.findall(r"[a-z0-9]+", chunk.text.lower()))
                lexical = len(query_tokens & tokens)
                if lexical == 0:
                    continue
                similarity = self._cosine(query_vector, chunk.embedding)
                candidates.append((lexical + similarity, chunk))
        candidates.sort(key=lambda item: (-item[0], item[1].document_id, item[1].position))
        return [chunk for _, chunk in candidates[:limit]]

    @staticmethod
    def _cosine(left: list[float], right: list[float]) -> float:
        """Calculate cosine similarity for equal-length vectors.

        Args:
            left: First vector.
            right: Second vector.

        Returns:
            Similarity score, or zero for zero-length magnitude.
        """
        numerator = sum(a * b for a, b in zip(left, right))
        magnitude = math.sqrt(sum(a * a for a in left)) * math.sqrt(sum(b * b for b in right))
        return numerator / magnitude if magnitude else 0.0
