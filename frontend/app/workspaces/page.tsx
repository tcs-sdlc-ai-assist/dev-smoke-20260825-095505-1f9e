import { AppShell } from "@/components/common/AppShell";
import { WorkspaceManager } from "@/components/workspaces/WorkspaceManager";

export default function WorkspacesPage(): JSX.Element {
  return (
    <AppShell>
      <section className="pageHeading" aria-labelledby="workspaces-heading">
        <p className="eyebrow">Knowledge spaces</p>
        <h1 id="workspaces-heading">Your workspaces</h1>
        <p>Create a focused home for documents, questions, and the people who need answers.</p>
      </section>
      <WorkspaceManager />
    </AppShell>
  );
}
