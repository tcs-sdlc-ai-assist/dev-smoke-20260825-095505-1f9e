import { NextRequest, NextResponse } from "next/server";

import { proxyWorkspaces } from "@/lib/apiClient";

export async function GET(request: NextRequest): Promise<NextResponse> {
  return proxyWorkspaces(request);
}

export async function POST(request: NextRequest): Promise<NextResponse> {
  return proxyWorkspaces(request);
}
