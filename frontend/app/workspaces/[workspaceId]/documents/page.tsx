"use client";

import { useCallback, useEffect, useState } from "react";
import { useParams } from "next/navigation";

import { AppShell } from "@/components/common/AppShell";
import { DocumentStatusRow } from "@/components/documents/DocumentStatusRow";
import { UploadDropzone } from "@/components/documents/UploadDropzone";
import type { Document } from "@/types/document";

async function documentRequest<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(path, options);
  if (!response.ok) { const error = (await response.json().catch(() => null)) as { detail?: string } | null; throw new Error(error?.detail ?? "Unable to complete the document request."); }
  return response.status === 204 ? undefined as T : response.json() as Promise<T>;
}

export default function DocumentsPage(): JSX.Element {
  const { workspaceId } = useParams<{ workspaceId: string }>();
  const [documents, setDocuments] = useState<Document[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [busyId, setBusyId] = useState<string | null>(null);
  const endpoint = `/api/documents?workspace_id=${encodeURIComponent(workspaceId)}`;
  const load = useCallback(async () => { try { setDocuments(await documentRequest<Document[]>(endpoint)); } catch (reason) { setError(reason instanceof Error ? reason.message : "Unable to load documents."); } }, [endpoint]);
  useEffect(() => { void load(); }, [load]);
  async function upload(file: File): Promise<void> { const body = new FormData(); body.set("file", file); const document = await documentRequest<Document>(endpoint, { method: "POST", body }); setDocuments((items) => [document, ...items]); }
  async function remove(document: Document): Promise<void> { setBusyId(document.id); try { await documentRequest<void>(`/api/documents/${document.id}?workspace_id=${encodeURIComponent(workspaceId)}`, { method: "DELETE" }); setDocuments((items) => items.filter((item) => item.id !== document.id)); } catch (reason) { setError(reason instanceof Error ? reason.message : "Unable to delete document."); } finally { setBusyId(null); } }
  async function reindex(document: Document): Promise<void> { setBusyId(document.id); try { const updated = await documentRequest<Document>(`/api/documents/${document.id}?workspace_id=${encodeURIComponent(workspaceId)}`, { method: "POST" }); setDocuments((items) => items.map((item) => item.id === updated.id ? updated : item)); } catch (reason) { setError(reason instanceof Error ? reason.message : "Unable to reindex document."); } finally { setBusyId(null); } }
  return <AppShell><header className="pageHeading"><p className="eyebrow">Workspace knowledge</p><h1>Documents</h1><p className="muted">Upload plain text, Markdown, or HTML. Local processing indexes each document immediately.</p></header><section className="workspaceGrid"><section className="createPanel"><h2>Add knowledge</h2><UploadDropzone onUpload={upload} /></section><section className="workspaceList" aria-busy={busyId !== null}><div className="sectionTitle"><h2>Ingestion status</h2><span>{documents.length}</span></div>{error ? <p className="error" role="alert">{error}</p> : null}{documents.length === 0 ? <p className="emptyState">No documents have been uploaded yet.</p> : documents.map((document) => <DocumentStatusRow key={document.id} document={document} onDelete={remove} onReindex={reindex} busy={busyId === document.id} />)}</section></section></AppShell>;
}