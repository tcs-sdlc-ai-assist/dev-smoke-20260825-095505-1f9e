"""Provide local in-memory persistence for workspace records."""

from collections import defaultdict
from datetime import datetime, timezone
from uuid import uuid4

from app.modules.document.models import Document, DocumentChunk, DocumentStatus
from app.modules.workspace.models import Workspace, WorkspaceMember, WorkspaceRole


class InMemoryRepository:
    """Store workspace records for the lifetime of the application process."""

    def __init__(self) -> None:
        """Initialize empty workspace and membership collections."""
        self._workspaces: dict[str, Workspace] = {}
        self._memberships: dict[str, dict[str, WorkspaceRole]] = defaultdict(dict)
        self._documents: dict[str, Document] = {}
        self._chunks: dict[str, list[DocumentChunk]] = defaultdict(list)

    async def create_workspace(self, name: str, owner_id: str) -> Workspace:
        """Persist a workspace and its creator as owner.

        Args:
            name: Validated workspace name.
            owner_id: Identity that owns the new workspace.

        Returns:
            The new workspace.
        """
        workspace = Workspace(
            id=str(uuid4()), name=name.strip(), owner_id=owner_id,
            created_at=datetime.now(timezone.utc),
        )
        self._workspaces[workspace.id] = workspace
        self._memberships[workspace.id][owner_id] = WorkspaceRole.OWNER
        return workspace

    async def list_workspaces(self, user_id: str) -> list[Workspace]:
        """List workspaces to which an identity belongs.

        Args:
            user_id: Identity whose memberships should be queried.

        Returns:
            Workspaces ordered newest first.
        """
        return sorted(
            [workspace for workspace in self._workspaces.values() if user_id in self._memberships[workspace.id]],
            key=lambda workspace: workspace.created_at,
            reverse=True,
        )

    async def get_workspace(self, workspace_id: str) -> Workspace | None:
        """Find a workspace by identifier.

        Args:
            workspace_id: Workspace identifier to look up.

        Returns:
            The workspace when it exists, otherwise None.
        """
        return self._workspaces.get(workspace_id)

    async def get_role(self, workspace_id: str, user_id: str) -> WorkspaceRole | None:
        """Read one identity's role within a workspace.

        Args:
            workspace_id: Workspace identifier.
            user_id: Identity to look up.

        Returns:
            The member role when assigned, otherwise None.
        """
        return self._memberships.get(workspace_id, {}).get(user_id)

    async def list_members(self, workspace_id: str) -> list[WorkspaceMember]:
        """List workspace members in a stable identity order.

        Args:
            workspace_id: Workspace identifier.

        Returns:
            Membership DTOs for the workspace.
        """
        return [WorkspaceMember(user_id=user_id, role=role) for user_id, role in sorted(self._memberships[workspace_id].items())]

    async def set_member(self, workspace_id: str, user_id: str, role: WorkspaceRole) -> WorkspaceMember:
        """Create or update a member role.

        Args:
            workspace_id: Workspace identifier.
            user_id: Identity to assign.
            role: Role to persist.

        Returns:
            The saved member DTO.
        """
        self._memberships[workspace_id][user_id] = role
        return WorkspaceMember(user_id=user_id, role=role)

    async def remove_member(self, workspace_id: str, user_id: str) -> bool:
        """Remove a non-owner membership.

        Args:
            workspace_id: Workspace identifier.
            user_id: Identity to remove.

        Returns:
            True when a membership was removed.
        """
        return self._memberships.get(workspace_id, {}).pop(user_id, None) is not None

    async def create_document(self, workspace_id: str, filename: str, content_type: str | None, size: int) -> Document:
        """Create a processing document record in a workspace.

        Args:
            workspace_id: Owning workspace identifier.
            filename: Source filename.
            content_type: Declared upload media type.
            size: Uploaded byte count.

        Returns:
            Newly created processing document.
        """
        now = datetime.now(timezone.utc)
        document = Document(id=str(uuid4()), workspace_id=workspace_id, filename=filename, content_type=content_type, size=size, status=DocumentStatus.PROCESSING, chunk_count=0, created_at=now, updated_at=now)
        self._documents[document.id] = document
        return document

    async def list_documents(self, workspace_id: str, document_status: DocumentStatus | None, page: int, size: int) -> list[Document]:
        """List workspace documents with filtering and pagination.

        Args:
            workspace_id: Owning workspace identifier.
            document_status: Optional lifecycle state to include.
            page: One-based result page.
            size: Maximum records per page.

        Returns:
            Newest matching document records for the requested page.
        """
        matches = [document for document in self._documents.values() if document.workspace_id == workspace_id and (document_status is None or document.status is document_status)]
        matches.sort(key=lambda document: document.created_at, reverse=True)
        start = (page - 1) * size
        return matches[start:start + size]

    async def get_document(self, document_id: str, workspace_id: str) -> Document | None:
        """Find a document only when it belongs to the requested workspace.

        Args:
            document_id: Document identifier to find.
            workspace_id: Expected owning workspace identifier.

        Returns:
            The document when it exists in the workspace, otherwise None.
        """
        document = self._documents.get(document_id)
        return document if document is not None and document.workspace_id == workspace_id else None

    async def mark_document_processing(self, document_id: str) -> Document:
        """Reset a document to processing and discard prior chunks.

        Args:
            document_id: Document identifier to reset.

        Returns:
            Updated processing document.
        """
        document = self._documents[document_id].model_copy(update={"status": DocumentStatus.PROCESSING, "error": None, "chunk_count": 0, "updated_at": datetime.now(timezone.utc)})
        self._documents[document_id] = document
        self._chunks.pop(document_id, None)
        return document

    async def mark_document_ready(self, document_id: str, chunks: list[DocumentChunk]) -> Document:
        """Persist indexed chunks and mark their document ready.

        Args:
            document_id: Document identifier to complete.
            chunks: Extracted and embedded document sections.

        Returns:
            Updated ready document.
        """
        document = self._documents[document_id].model_copy(update={"status": DocumentStatus.READY, "error": None, "chunk_count": len(chunks), "updated_at": datetime.now(timezone.utc)})
        self._documents[document_id] = document
        self._chunks[document_id] = chunks
        return document

    async def mark_document_error(self, document_id: str, error: str) -> Document:
        """Mark a document as failed and remove stale chunks.

        Args:
            document_id: Document identifier to update.
            error: Safe human-readable processing failure.

        Returns:
            Updated error document.
        """
        document = self._documents[document_id].model_copy(update={"status": DocumentStatus.ERROR, "error": error, "chunk_count": 0, "updated_at": datetime.now(timezone.utc)})
        self._documents[document_id] = document
        self._chunks.pop(document_id, None)
        return document

    async def delete_document(self, document_id: str, workspace_id: str) -> bool:
        """Delete a document and chunks when it belongs to a workspace.

        Args:
            document_id: Document identifier to delete.
            workspace_id: Expected owning workspace identifier.

        Returns:
            True when a document was removed.
        """
        if await self.get_document(document_id, workspace_id) is None:
            return False
        self._documents.pop(document_id, None)
        self._chunks.pop(document_id, None)
        return True


repository = InMemoryRepository()
