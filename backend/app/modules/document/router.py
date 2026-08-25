"""Expose workspace-scoped document ingestion HTTP endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, File, Query, Response, UploadFile, status

from app.core.deps import get_repository, require_workspace_member
from app.core.repository import InMemoryRepository
from app.core.security import get_current_user_id
from app.modules.document.models import Document, DocumentStatus
from app.modules.document.service import DocumentService
from app.modules.document.storage import LocalDocumentStorage, storage

router = APIRouter(prefix="/api/v1/documents", tags=["documents"])


def get_document_service(repo: Annotated[InMemoryRepository, Depends(get_repository)]) -> DocumentService:
    """Build a document service for one request.

    Args:
        repo: Request persistence repository.

    Returns:
        A document service bound to local storage.
    """
    return DocumentService(repo, storage)


async def authorize_workspace(workspace_id: str, user_id: str, repo: InMemoryRepository) -> None:
    """Apply the shared workspace membership dependency to a query workspace ID.

    Args:
        workspace_id: Workspace identifier from request data.
        user_id: Resolved requester identity.
        repo: Persistence dependency used by membership checks.
    """
    await require_workspace_member(workspace_id, user_id, repo)


@router.post("", response_model=Document, status_code=status.HTTP_201_CREATED)
async def upload_document(
    workspace_id: Annotated[str, Query(min_length=1)],
    file: Annotated[UploadFile, File(...)],
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
    service: Annotated[DocumentService, Depends(get_document_service)],
) -> Document:
    """Upload and immediately process a workspace document.

    Args:
        workspace_id: Target workspace identifier.
        file: Multipart source file.
        user_id: Current user identity.
        repo: Request repository dependency.
        service: Document application service.

    Returns:
        Ready or error document record.
    """
    await authorize_workspace(workspace_id, user_id, repo)
    return await service.upload(workspace_id, file)


@router.get("", response_model=list[Document])
async def list_documents(
    workspace_id: Annotated[str, Query(min_length=1)],
    document_status: Annotated[DocumentStatus | None, Query(alias="status")] = None,
    page: Annotated[int, Query(ge=1)] = 1,
    size: Annotated[int, Query(ge=1, le=100)] = 20,
    user_id: Annotated[str, Depends(get_current_user_id)] = "",
    repo: Annotated[InMemoryRepository, Depends(get_repository)] = None,
    service: Annotated[DocumentService, Depends(get_document_service)] = None,
) -> list[Document]:
    """List documents visible within an authorized workspace.

    Args:
        workspace_id: Workspace identifier to query.
        document_status: Optional state filter.
        page: One-based result page.
        size: Result page size.
        user_id: Current user identity.
        repo: Request repository dependency.
        service: Document application service.

    Returns:
        Workspace document records.
    """
    await authorize_workspace(workspace_id, user_id, repo)
    return await service.list(workspace_id, document_status, page, size)


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(
    document_id: str,
    workspace_id: Annotated[str, Query(min_length=1)],
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
    service: Annotated[DocumentService, Depends(get_document_service)],
) -> Response:
    """Delete one document from an authorized workspace.

    Args:
        document_id: Document identifier to delete.
        workspace_id: Owning workspace identifier.
        user_id: Current user identity.
        repo: Request repository dependency.
        service: Document application service.

    Returns:
        Empty success response.
    """
    await authorize_workspace(workspace_id, user_id, repo)
    await service.delete(document_id, workspace_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/{document_id}/reindex", response_model=Document)
async def reindex_document(
    document_id: str,
    workspace_id: Annotated[str, Query(min_length=1)],
    user_id: Annotated[str, Depends(get_current_user_id)],
    repo: Annotated[InMemoryRepository, Depends(get_repository)],
    service: Annotated[DocumentService, Depends(get_document_service)],
) -> Document:
    """Reprocess one document in an authorized workspace.

    Args:
        document_id: Document identifier to reindex.
        workspace_id: Owning workspace identifier.
        user_id: Current user identity.
        repo: Request repository dependency.
        service: Document application service.

    Returns:
        Newly processed document record.
    """
    await authorize_workspace(workspace_id, user_id, repo)
    return await service.reindex(document_id, workspace_id)