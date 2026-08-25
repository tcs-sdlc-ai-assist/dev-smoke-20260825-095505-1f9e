import type { StreamEvent } from "@/types/conversation";

export async function consumeSse(response: Response, onEvent: (event: StreamEvent) => void): Promise<void> {
  if (!response.ok || !response.body) throw new Error("Unable to start the grounded answer stream.");
  const reader = response.body.getReader(); const decoder = new TextDecoder(); let buffer = "";
  for (;;) {
    const result = await reader.read(); if (result.done) break;
    buffer += decoder.decode(result.value, { stream: true });
    const frames = buffer.split("\n\n"); buffer = frames.pop() ?? "";
    for (const frame of frames) {
      const name = frame.match(/^event: (.+)$/m)?.[1]; const data = frame.match(/^data: (.+)$/m)?.[1];
      if (name && data) onEvent({ event: name, data: JSON.parse(data) } as StreamEvent);
    }
  }
}