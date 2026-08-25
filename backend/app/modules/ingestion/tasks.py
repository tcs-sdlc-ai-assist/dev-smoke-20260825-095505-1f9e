"""Run the local synchronous document ingestion pipeline."""

from app.core.repository import InMemoryRepository
from app.modules.document.models import Document, DocumentChunk, DocumentStatus
from app.modules.document.storage import LocalDocumentStorage
from app.modules.ingestion.chunker import chunk_text
from app.modules.ingestion.embedder import ChunkEmbedder
from app.modules.ingestion.extractors import EmptyDocumentError, UnsupportedDocumentError, extract_text


async def process_document(
    document: Document,
    repository: InMemoryRepository,
    storage: LocalDocumentStorage,
    embedder: ChunkEmbedder,
) -> Document:
    """Extract, chunk, embed, and persist a document immediately.

    Args:
        document: Processing document record.
        repository: Storage for document metadata and chunks.
        storage: Raw-file storage implementation.
        embedder: Chunk vectorization service.

    Returns:
        The final ready or error document record.
    """
    content = await storage.load(document.id)
    try:
        if content is None:
            raise EmptyDocumentError("Uploaded document content is unavailable")
        chunks = chunk_text(extract_text(document.filename, content))
        if not chunks:
            raise EmptyDocumentError("Document does not contain extractable text")
        vectors = await embedder.embed_chunks(chunks)
        records = [DocumentChunk(id=f"{document.id}:{position}", document_id=document.id, workspace_id=document.workspace_id, position=position, text=text, embedding=vectors[position]) for position, text in enumerate(chunks)]
        return await repository.mark_document_ready(document.id, records)
    except (UnsupportedDocumentError, EmptyDocumentError, UnicodeError, ValueError) as error:
        return await repository.mark_document_error(document.id, str(error))