import { Button } from "@/components/common/Button";
import type { Document } from "@/types/document";

type DocumentStatusRowProps = {
  document: Document;
  onDelete: (document: Document) => void;
  onReindex: (document: Document) => void;
  busy?: boolean;
};

export function DocumentStatusRow({ document, onDelete, onReindex, busy = false }: DocumentStatusRowProps): JSX.Element {
  const statusText = document.status === "ready" ? `${document.chunk_count} indexed section${document.chunk_count === 1 ? "" : "s"}` : document.status === "error" ? document.error ?? "Could not process document" : "Processing";
  return <article className="workspaceItem"><div className="sectionTitle"><div><h3>{document.filename}</h3><p className="muted" role="status">{document.status} · {statusText}</p></div><div><Button variant="ghost" type="button" disabled={busy} onClick={() => onReindex(document)}>Reindex</Button><Button variant="ghost" type="button" disabled={busy} onClick={() => onDelete(document)}>Delete</Button></div></div></article>;
}