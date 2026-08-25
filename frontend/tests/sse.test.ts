import { describe, expect, it } from "vitest";
import { consumeSse } from "@/lib/sse";

describe("consumeSse", () => {
  it("parses split POST SSE frames in order", async () => {
    const stream = new ReadableStream<Uint8Array>({ start(controller) { controller.enqueue(new TextEncoder().encode('event: token\ndata: {"text":"Hello "}\n\nevent: citations\ndata: {"items":[]}\n')); controller.enqueue(new TextEncoder().encode('\nevent: done\ndata: {"conversation_id":"c1"}\n\n')); controller.close(); } });
    const events: string[] = []; await consumeSse(new Response(stream, { status: 200 }), (event) => events.push(event.event));
    expect(events).toEqual(["token", "citations", "done"]);
  });
});