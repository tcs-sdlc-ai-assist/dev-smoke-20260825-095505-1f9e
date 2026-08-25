"""Define conversation, message, citation, and feedback records."""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class MessageRole(str, Enum):
    """Identify the author role of a conversation message."""

    USER = "user"
    ASSISTANT = "assistant"


class Citation(BaseModel):
    """Describe a source chunk that supports an answer."""

    document_id: str
    document_name: str
    chunk_id: str
    excerpt: str


class ConversationMessage(BaseModel):
    """Represent one persisted chat turn."""

    id: str
    conversation_id: str
    role: MessageRole
    content: str
    citations: list[Citation] = Field(default_factory=list)
    created_at: datetime


class Conversation(BaseModel):
    """Represent a workspace-scoped conversation."""

    id: str
    workspace_id: str
    user_id: str
    title: str
    created_at: datetime
    updated_at: datetime
    messages: list[ConversationMessage] = Field(default_factory=list)


class QueryRequest(BaseModel):
    """Validate a grounded query request."""

    workspace_id: str = Field(min_length=1)
    conversation_id: str | None = None
    question: str = Field(min_length=1, max_length=4000)
    document_ids: list[str] | None = None


class FeedbackRequest(BaseModel):
    """Validate feedback for an assistant message."""

    rating: int = Field(ge=-1, le=1)
    comment: str | None = Field(default=None, max_length=1000)


class MessageFeedback(BaseModel):
    """Persist a user's quality signal for an assistant message."""

    id: str
    message_id: str
    workspace_id: str
    user_id: str
    rating: int
    comment: str | None = None
    created_at: datetime
