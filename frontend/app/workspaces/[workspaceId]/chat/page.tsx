"use client";
import { useParams } from "next/navigation";
import { ChatWorkspace } from "@/components/chat/ChatWorkspace";
import { AppShell } from "@/components/common/AppShell";
export default function ChatPage(): JSX.Element { const { workspaceId } = useParams<{ workspaceId: string }>(); return <AppShell><header className="pageHeading"><p className="eyebrow">Workspace knowledge</p><h1>Grounded chat</h1><p className="muted">Answers are limited to retrieved workspace evidence and every answer exposes its sources.</p></header><ChatWorkspace workspaceId={workspaceId} /></AppShell>; }