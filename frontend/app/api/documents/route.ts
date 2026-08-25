import { NextRequest, NextResponse } from "next/server";

const upstreamBaseUrl = process.env.FASTAPI_INTERNAL_URL ?? "";

async function proxyDocuments(request: NextRequest): Promise<NextResponse> {
  const target = new URL(`/api/v1/documents${request.nextUrl.search}`, upstreamBaseUrl);
  const headers = new Headers();
  const userId = request.headers.get("x-user-id");
  const contentType = request.headers.get("content-type");
  if (userId) headers.set("x-user-id", userId);
  if (contentType) headers.set("content-type", contentType);
  try {
    const upstream = await fetch(target, { method: request.method, headers, body: request.method === "POST" ? await request.arrayBuffer() : undefined, cache: "no-store" });
    return new NextResponse(upstream.body, { status: upstream.status, headers: { "content-type": upstream.headers.get("content-type") ?? "application/json" } });
  } catch {
    return NextResponse.json({ detail: "Document service is unavailable" }, { status: 502 });
  }
}

export async function GET(request: NextRequest): Promise<NextResponse> { return proxyDocuments(request); }
export async function POST(request: NextRequest): Promise<NextResponse> { return proxyDocuments(request); }