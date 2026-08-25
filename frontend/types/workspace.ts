export type WorkspaceRole = "owner" | "member";

export interface Workspace {
  id: string;
  name: string;
  owner_id: string;
  created_at: string;
}

export interface WorkspaceMember {
  user_id: string;
  role: WorkspaceRole;
}
