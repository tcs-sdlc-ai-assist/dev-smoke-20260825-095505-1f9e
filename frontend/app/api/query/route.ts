import { NextRequest, NextResponse } from "next/server";
const upstreamBaseUrl = process.env.FASTAPI_INTERNAL_URL ?? "";
export async function POST(request: NextRequest): Promise<NextResponse> {
  try { const upstream = await fetch(new URL("/api/v1/query", upstreamBaseUrl), { method: "POST", headers: { "content-type": "application/json", ...(request.headers.get("x-user-id") ? { "x-user-id": request.headers.get("x-user-id")! } : {}) }, body: await request.text(), cache: "no-store" }); return new NextResponse(upstream.body, { status: upstream.status, headers: { "content-type": upstream.headers.get("content-type") ?? "text/event-stream", "cache-control": "no-cache" } }); }
  catch { return NextResponse.json({ detail: "Query service is unavailable" }, { status: 502 }); }
}