import { NextRequest, NextResponse } from "next/server";

const upstreamBaseUrl = process.env.FASTAPI_INTERNAL_URL ?? "";

export async function GET(request: NextRequest, { params }: { params: { id: string } }): Promise<NextResponse> {
  try {
    const upstream = await fetch(new URL(`/api/v1/workspaces/${params.id}/usage${request.nextUrl.search}`, upstreamBaseUrl), { headers: request.headers.get("x-user-id") ? { "x-user-id": request.headers.get("x-user-id")! } : {}, cache: "no-store" });
    return new NextResponse(upstream.body, { status: upstream.status, headers: { "content-type": upstream.headers.get("content-type") ?? "application/json" } });
  } catch { return NextResponse.json({ detail: "Usage service is unavailable" }, { status: 502 }); }
}
