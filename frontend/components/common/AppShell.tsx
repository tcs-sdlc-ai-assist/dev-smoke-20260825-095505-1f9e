import type { PropsWithChildren } from "react";
import Link from "next/link";

export function AppShell({ children }: PropsWithChildren): JSX.Element {
  return (
    <div className="appShell">
      <header className="siteHeader">
        <Link className="brand" href="/workspaces" aria-label="DocMind workspaces">
          <span className="brandMark" aria-hidden="true">D</span>
          <span>DocMind</span>
        </Link>
        <span className="userIdentity">Signed in as demo-user</span>
      </header>
      <main className="content">{children}</main>
    </div>
  );
}
