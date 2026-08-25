"""Define document ingestion records and HTTP response models."""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class DocumentStatus(str, Enum):
    """Describe the lifecycle state of an uploaded document."""

    PROCESSING = "processing"
    READY = "ready"
    ERROR = "error"


class Document(BaseModel):
    """Represent a workspace-scoped uploaded document.

    Attributes:
        id: Stable document identifier.
        workspace_id: Owning workspace identifier.
        filename: Original uploaded filename.
        content_type: Declared media type.
        size: Uploaded byte count.
        status: Current ingestion lifecycle state.
        error: Human-readable processing failure when applicable.
        chunk_count: Number of searchable chunks.
        created_at: UTC creation timestamp.
        updated_at: UTC most recent processing timestamp.
    """

    model_config = ConfigDict(from_attributes=True)

    id: str
    workspace_id: str
    filename: str
    content_type: str | None = None
    size: int = Field(ge=0)
    status: DocumentStatus
    error: str | None = None
    chunk_count: int = Field(ge=0)
    created_at: datetime
    updated_at: datetime


class DocumentChunk(BaseModel):
    """Represent one extracted and embedded document section.

    Attributes:
        id: Stable chunk identifier.
        document_id: Parent document identifier.
        workspace_id: Owning workspace identifier.
        position: Zero-based source order.
        text: Extracted text section.
        embedding: Deterministic local vector representation.
    """

    id: str
    document_id: str
    workspace_id: str
    position: int
    text: str
    embedding: list[float]
