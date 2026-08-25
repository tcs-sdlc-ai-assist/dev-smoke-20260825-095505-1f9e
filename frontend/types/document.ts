export type DocumentStatus = "processing" | "ready" | "error";

export type Document = {
  id: string;
  workspace_id: string;
  filename: string;
  content_type: string | null;
  size: number;
  status: DocumentStatus;
  error: string | null;
  chunk_count: number;
  created_at: string;
  updated_at: string;
};