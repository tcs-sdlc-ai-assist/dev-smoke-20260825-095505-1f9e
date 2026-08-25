"""Apply an embedding provider to extracted document chunks."""

from app.providers.embedding_provider import EmbeddingProvider


class ChunkEmbedder:
    """Batch deterministic vectors for document chunks."""

    def __init__(self, provider: EmbeddingProvider) -> None:
        """Bind an embedding provider.

        Args:
            provider: Vectorization implementation to invoke.
        """
        self._provider = provider

    async def embed_chunks(self, chunks: list[str]) -> list[list[float]]:
        """Embed chunks in their original source order.

        Args:
            chunks: Non-empty source sections.

        Returns:
            Vectors corresponding positionally to chunks.
        """
        return await self._provider.embed(chunks)