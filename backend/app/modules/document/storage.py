"""Provide a local raw-file storage implementation for ingestion."""


class LocalDocumentStorage:
    """Keep uploaded bytes in process memory for local runtime use."""

    def __init__(self) -> None:
        """Initialize an empty object collection."""
        self._objects: dict[str, bytes] = {}

    async def save(self, document_id: str, content: bytes) -> None:
        """Store raw bytes for a document.

        Args:
            document_id: Identifier used as the storage key.
            content: Uploaded raw file content.
        """
        self._objects[document_id] = content

    async def load(self, document_id: str) -> bytes | None:
        """Load raw bytes previously stored for a document.

        Args:
            document_id: Identifier used as the storage key.

        Returns:
            Stored bytes when present, otherwise None.
        """
        return self._objects.get(document_id)

    async def delete(self, document_id: str) -> None:
        """Remove raw bytes for a document.

        Args:
            document_id: Identifier used as the storage key.
        """
        self._objects.pop(document_id, None)


storage = LocalDocumentStorage()