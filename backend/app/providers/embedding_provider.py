"""Define deterministic local embedding support."""

from abc import ABC, abstractmethod
from hashlib import sha256


class EmbeddingProvider(ABC):
    """Specify the vectorization capability used by ingestion."""

    @abstractmethod
    async def embed(self, texts: list[str]) -> list[list[float]]:
        """Create one vector for every supplied text.

        Args:
            texts: Non-empty text sections to represent.

        Returns:
            Vectors in the same order as the input texts.
        """


class DeterministicEmbeddingProvider(EmbeddingProvider):
    """Generate repeatable fixed-size vectors without external services."""

    async def embed(self, texts: list[str]) -> list[list[float]]:
        """Generate normalized hash-derived vectors.

        Args:
            texts: Text sections to vectorize.

        Returns:
            Twelve-dimensional deterministic vectors in input order.
        """
        vectors: list[list[float]] = []
        for text in texts:
            digest = sha256(text.encode("utf-8")).digest()
            vectors.append([round(byte / 255.0, 6) for byte in digest[:12]])
        return vectors
