"""Coordinate workspace-scoped document ingestion operations."""

from fastapi import HTTPException, UploadFile, status

from app.core.repository import InMemoryRepository
from app.modules.document.models import Document, DocumentStatus
from app.modules.document.storage import LocalDocumentStorage
from app.modules.ingestion.embedder import ChunkEmbedder
from app.modules.ingestion.tasks import process_document
from app.providers.embedding_provider import DeterministicEmbeddingProvider


class DocumentService:
    """Manage document records, raw files, and local processing."""

    def __init__(self, repository: InMemoryRepository, storage: LocalDocumentStorage) -> None:
        """Bind persistence and raw-file storage dependencies.

        Args:
            repository: Workspace-scoped document repository.
            storage: Raw upload storage implementation.
        """
        self._repository = repository
        self._storage = storage
        self._embedder = ChunkEmbedder(DeterministicEmbeddingProvider())

    async def upload(self, workspace_id: str, file: UploadFile) -> Document:
        """Persist and immediately process an uploaded document.

        Args:
            workspace_id: Authorized workspace destination.
            file: Incoming multipart upload.

        Returns:
            Document record in its completed status.

        Raises:
            HTTPException: If no filename was provided.
        """
        if not file.filename:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="A filename is required")
        content = await file.read()
        document = await self._repository.create_document(workspace_id, file.filename, file.content_type, len(content))
        await self._storage.save(document.id, content)
        return await process_document(document, self._repository, self._storage, self._embedder)

    async def list(self, workspace_id: str, document_status: DocumentStatus | None, page: int, size: int) -> list[Document]:
        """List a workspace's documents with optional status filtering.

        Args:
            workspace_id: Authorized workspace identifier.
            document_status: Optional lifecycle state filter.
            page: One-based result page.
            size: Maximum records per page.

        Returns:
            Matching document records.
        """
        return await self._repository.list_documents(workspace_id, document_status, page, size)

    async def delete(self, document_id: str, workspace_id: str) -> None:
        """Delete a workspace-owned document and its raw content.

        Args:
            document_id: Document identifier.
            workspace_id: Authorized workspace identifier.

        Raises:
            HTTPException: If the document is missing or belongs elsewhere.
        """
        if not await self._repository.delete_document(document_id, workspace_id):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
        await self._storage.delete(document_id)

    async def reindex(self, document_id: str, workspace_id: str) -> Document:
        """Re-run immediate extraction and indexing for a workspace document.

        Args:
            document_id: Document identifier.
            workspace_id: Authorized workspace identifier.

        Returns:
            The reprocessed document record.

        Raises:
            HTTPException: If the document is missing or belongs elsewhere.
        """
        document = await self._repository.get_document(document_id, workspace_id)
        if document is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
        processing = await self._repository.mark_document_processing(document.id)
        return await process_document(processing, self._repository, self._storage, self._embedder)