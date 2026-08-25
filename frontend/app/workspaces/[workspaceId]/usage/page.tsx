"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { AppShell } from "@/components/common/AppShell";
import { UsageMetrics, UsageSummary } from "@/components/usage/UsageSummary";

export default function UsagePage(): JSX.Element {
  const { workspaceId } = useParams<{ workspaceId: string }>();
  const [metrics, setMetrics] = useState<UsageMetrics | null>(null);
  const [error, setError] = useState<string | null>(null);
  useEffect(() => { fetch(`/api/workspaces/${workspaceId}/usage`).then(async response => { if (!response.ok) throw new Error("Usage is unavailable."); return response.json() as Promise<UsageMetrics>; }).then(setMetrics).catch(reason => setError(reason instanceof Error ? reason.message : "Usage is unavailable.")); }, [workspaceId]);
  return <AppShell><main className="content">{error ? <p role="alert" className="error">{error}</p> : metrics ? <UsageSummary metrics={metrics} /> : <p className="muted" aria-live="polite">Calculating workspace usage…</p>}</main></AppShell>;
}
