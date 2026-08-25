import { NextRequest, NextResponse } from "next/server";

const upstreamBaseUrl = process.env.FASTAPI_INTERNAL_URL ?? "http://localhost:8000";

type RouteContext = { params: { id: string } };

async function proxyDocumentAction(request: NextRequest, context: RouteContext): Promise<NextResponse> {
  const suffix = request.method === "POST" ? "/reindex" : "";
  const target = new URL(`/api/v1/documents/${encodeURIComponent(context.params.id)}${suffix}${request.nextUrl.search}`, upstreamBaseUrl);
  const headers = new Headers();
  const userId = request.headers.get("x-user-id");
  if (userId) headers.set("x-user-id", userId);
  try {
    const upstream = await fetch(target, { method: request.method, headers, cache: "no-store" });
    return new NextResponse(upstream.body, { status: upstream.status, headers: { "content-type": upstream.headers.get("content-type") ?? "application/json" } });
  } catch {
    return NextResponse.json({ detail: "Document service is unavailable" }, { status: 502 });
  }
}

export async function DELETE(request: NextRequest, context: RouteContext): Promise<NextResponse> { return proxyDocumentAction(request, context); }
export async function POST(request: NextRequest, context: RouteContext): Promise<NextResponse> { return proxyDocumentAction(request, context); }