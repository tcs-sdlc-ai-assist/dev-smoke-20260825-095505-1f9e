// @vitest-environment jsdom

import "@testing-library/jest-dom/vitest";
import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";

import { WorkspaceManager } from "@/components/workspaces/WorkspaceManager";

afterEach(() => vi.restoreAllMocks());

describe("WorkspaceManager", () => {
  it("loads and creates a workspace through the same-origin BFF", async () => {
    const fetchMock = vi.fn()
      .mockResolvedValueOnce(new Response(JSON.stringify([]), { status: 200 }))
      .mockResolvedValueOnce(new Response(JSON.stringify({ id: "w1", name: "Research", owner_id: "demo-user", created_at: "2026-01-01T00:00:00Z" }), { status: 201 }));
    vi.stubGlobal("fetch", fetchMock);
    render(<WorkspaceManager />);
    await screen.findByText("No workspace yet. Create your first one to begin.");
    fireEvent.change(screen.getByLabelText("Workspace name"), { target: { value: "Research" } });
    fireEvent.click(screen.getByRole("button", { name: "Create workspace" }));
    await screen.findByRole("heading", { name: "Research" });
    expect(fetchMock.mock.calls[0][0]).toBe("/api/workspaces");
    await waitFor(() => expect(fetchMock.mock.calls[1][0]).toBe("/api/workspaces"));
  });

  it("shows an accessible validation error for an empty name", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(new Response(JSON.stringify([]), { status: 200 })));
    render(<WorkspaceManager />);
    await screen.findByText("No workspace yet. Create your first one to begin.");
    fireEvent.click(screen.getByRole("button", { name: "Create workspace" }));
    expect(screen.getByRole("alert")).toHaveTextContent("Enter a workspace name.");
  });
});
