import { NextRequest, NextResponse } from "next/server";

const upstreamBaseUrl = process.env.FASTAPI_INTERNAL_URL ?? "http://localhost:8000";

export async function proxyWorkspaces(request: NextRequest): Promise<NextResponse> {
  const target = new URL("/api/v1/workspaces", upstreamBaseUrl);
  const headers = new Headers();
  const userId = request.headers.get("x-user-id");

  if (userId) {
    headers.set("x-user-id", userId);
  }
  headers.set("content-type", "application/json");

  try {
    const upstream = await fetch(target, {
      method: request.method,
      headers,
      body: request.method === "POST" ? await request.text() : undefined,
      cache: "no-store",
    });
    return new NextResponse(upstream.body, {
      status: upstream.status,
      headers: { "content-type": upstream.headers.get("content-type") ?? "application/json" },
    });
  } catch {
    return NextResponse.json({ detail: "Workspace service is unavailable" }, { status: 502 });
  }
}
