"""Map retrieved chunks into safe client citations."""

from app.modules.conversation.models import Citation
from app.modules.document.models import Document, DocumentChunk


def map_citations(chunks: list[DocumentChunk], documents: dict[str, Document]) -> list[Citation]:
    """Create display citations from retrieved workspace chunks.

    Args:
        chunks: Retrieved source chunks.
        documents: Documents keyed by identifier.

    Returns:
        Citations with source names and bounded excerpts.
    """
    return [Citation(document_id=chunk.document_id, document_name=documents[chunk.document_id].filename, chunk_id=chunk.id, excerpt=chunk.text[:500]) for chunk in chunks if chunk.document_id in documents]
