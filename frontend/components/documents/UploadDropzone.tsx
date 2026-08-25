"use client";

import { ChangeEvent, FormEvent, useState } from "react";

import { Button } from "@/components/common/Button";

type UploadDropzoneProps = { onUpload: (file: File) => Promise<void> };

export function UploadDropzone({ onUpload }: UploadDropzoneProps): JSX.Element {
  const [file, setFile] = useState<File | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  function selectFile(event: ChangeEvent<HTMLInputElement>): void { setFile(event.target.files?.[0] ?? null); setError(null); }
  async function submit(event: FormEvent<HTMLFormElement>): Promise<void> {
    event.preventDefault();
    if (!file) { setError("Choose a .txt, .md, or .html file."); return; }
    setBusy(true); setError(null);
    try { await onUpload(file); setFile(null); } catch (reason) { setError(reason instanceof Error ? reason.message : "Unable to upload document."); } finally { setBusy(false); }
  }
  return <form onSubmit={submit} noValidate><label htmlFor="document-file">Upload document</label><input id="document-file" type="file" accept=".txt,.md,.html,.htm,text/plain,text/markdown,text/html" onChange={selectFile} aria-required="true" aria-invalid={Boolean(error)} aria-describedby={error ? "document-upload-error" : undefined} />{error ? <p id="document-upload-error" className="error" role="alert">{error}</p> : null}<Button type="submit" disabled={busy}>{busy ? "Processing…" : "Upload document"}</Button></form>;
}