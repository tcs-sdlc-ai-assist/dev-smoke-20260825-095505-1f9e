import "@testing-library/jest-dom/vitest";
import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";

import { DocumentStatusRow } from "@/components/documents/DocumentStatusRow";

const document = { id: "document-1", workspace_id: "workspace-1", filename: "notes.md", content_type: "text/markdown", size: 20, status: "ready" as const, error: null, chunk_count: 2, created_at: "2026-01-01T00:00:00Z", updated_at: "2026-01-01T00:00:00Z" };

describe("DocumentStatusRow", () => {
  it("renders the ready status and invokes document actions", () => {
    const onDelete = vi.fn(); const onReindex = vi.fn();
    render(<DocumentStatusRow document={document} onDelete={onDelete} onReindex={onReindex} />);
    expect(screen.getByText("notes.md")).toBeInTheDocument();
    expect(screen.getByText(/2 indexed sections/)).toBeInTheDocument();
    fireEvent.click(screen.getByRole("button", { name: "Reindex" })); fireEvent.click(screen.getByRole("button", { name: "Delete" }));
    expect(onReindex).toHaveBeenCalledWith(document); expect(onDelete).toHaveBeenCalledWith(document);
  });

  it("displays an ingestion error", () => {
    render(<DocumentStatusRow document={{ ...document, status: "error", error: "Unsupported format" }} onDelete={vi.fn()} onReindex={vi.fn()} />);
    expect(screen.getByText(/Unsupported format/)).toBeInTheDocument();
  });
});