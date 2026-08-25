"use client";

import { FormEvent, useEffect, useState } from "react";
import Link from "next/link";

import { Button } from "@/components/common/Button";
import { createWorkspace, listWorkspaces } from "@/lib/clientApi";
import type { Workspace } from "@/types/workspace";

export function WorkspaceManager(): JSX.Element {
  const [workspaces, setWorkspaces] = useState<Workspace[]>([]);
  const [name, setName] = useState("");
  const [isLoading, setIsLoading] = useState(true);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [notice, setNotice] = useState<string | null>(null);

  useEffect(() => {
    let active = true;
    listWorkspaces()
      .then((items) => active && setWorkspaces(items))
      .catch((reason: unknown) => active && setError(reason instanceof Error ? reason.message : "Unable to load workspaces."))
      .finally(() => active && setIsLoading(false));
    return () => { active = false; };
  }, []);

  async function handleSubmit(event: FormEvent<HTMLFormElement>): Promise<void> {
    event.preventDefault();
    const trimmedName = name.trim();
    if (!trimmedName) {
      setError("Enter a workspace name.");
      return;
    }
    setIsSubmitting(true);
    setError(null);
    setNotice(null);
    try {
      const workspace = await createWorkspace(trimmedName);
      setWorkspaces((items) => [workspace, ...items]);
      setName("");
      setNotice(`${workspace.name} is ready.`);
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Unable to create the workspace.");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <div className="workspaceGrid">
      <section className="createPanel" aria-labelledby="create-workspace-heading">
        <h2 id="create-workspace-heading">Start a workspace</h2>
        <p className="muted">Keep related documents and collaborators together.</p>
        <form onSubmit={handleSubmit} noValidate>
          <label htmlFor="workspace-name">Workspace name</label>
          <input id="workspace-name" value={name} onChange={(event) => setName(event.target.value)} aria-required="true" aria-invalid={Boolean(error)} aria-describedby={error ? "workspace-error" : undefined} maxLength={120} placeholder="e.g. Product research" />
          {error && <p id="workspace-error" className="error" role="alert">{error}</p>}
          <Button type="submit" disabled={isSubmitting}>{isSubmitting ? "Creating…" : "Create workspace"}</Button>
        </form>
        <p className="notice" aria-live="polite">{notice}</p>
      </section>
      <section className="workspaceList" aria-labelledby="workspace-list-heading" aria-busy={isLoading}>
        <div className="sectionTitle"><h2 id="workspace-list-heading">Available to you</h2><span>{workspaces.length}</span></div>
        {isLoading ? <p className="muted">Loading workspaces…</p> : null}
        {!isLoading && workspaces.length === 0 ? <p className="emptyState">No workspace yet. Create your first one to begin.</p> : null}
        <ul>
          {workspaces.map((workspace) => <li key={workspace.id}><Link className="workspaceItem" href={`/workspaces/${workspace.id}/documents`}><h3>{workspace.name}</h3><p>Owner · {workspace.owner_id}</p></Link></li>)}
        </ul>
      </section>
    </div>
  );
}
