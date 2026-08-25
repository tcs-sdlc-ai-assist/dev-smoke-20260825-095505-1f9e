import type { Workspace } from "@/types/workspace";

async function request<T>(method: "GET" | "POST", body?: unknown): Promise<T> {
  const response = await fetch("/api/workspaces", {
    method,
    headers: body ? { "content-type": "application/json" } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!response.ok) {
    const error = (await response.json().catch(() => null)) as { detail?: string } | null;
    throw new Error(error?.detail ?? "Unable to complete the workspace request.");
  }
  return response.json() as Promise<T>;
}

export function listWorkspaces(): Promise<Workspace[]> {
  return request<Workspace[]>("GET");
}

export function createWorkspace(name: string): Promise<Workspace> {
  return request<Workspace>("POST", { name });
}
