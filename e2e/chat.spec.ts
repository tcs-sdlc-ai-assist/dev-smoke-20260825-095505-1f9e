import { expect, test } from "@playwright/test";

async function createWorkspace(page: import("@playwright/test").Page, name: string): Promise<string> {
  await page.goto("/workspaces"); await page.getByLabel("Workspace name").fill(name); await page.getByRole("button", { name: "Create workspace" }).click();
  const link = page.getByRole("link", { name: new RegExp(name) }).first(); await expect(link).toBeVisible(); return (await link.getAttribute("href"))!.split("/")[2];
}

test("uploads, streams a cited answer, opens its source, records feedback, and reports usage", async ({ page }) => {
  const errors: string[] = [];
  page.on("console", message => { if (message.type() === "error") errors.push(message.text()); });
  page.on("pageerror", error => errors.push(error.message));
  const workspaceId = await createWorkspace(page, "Chat E2E");
  await page.goto(`/workspaces/${workspaceId}/documents`);
  await page.getByLabel("Upload document").setInputFiles({ name: "policy.txt", mimeType: "text/plain", buffer: Buffer.from("EU orders may be refunded within 30 days.") });
  await page.getByRole("button", { name: "Upload document" }).click();
  await expect(page.getByText("policy.txt")).toBeVisible();
  await page.goto(`/workspaces/${workspaceId}/chat`);
  await page.getByLabel("Question").fill("What is the EU refund policy?");
  const [response] = await Promise.all([page.waitForResponse(response => response.url().includes("/api/query") && response.request().method() === "POST"), page.getByRole("button", { name: "Ask workspace" }).click()]);
  expect(response.headers()["content-type"]).toContain("text/event-stream");
  await expect(page.getByText("EU orders may be refunded within 30 days.")).toBeVisible();
  await page.getByRole("button", { name: /policy.txt/ }).click();
  await expect(page.getByRole("complementary")).toContainText("EU orders may be refunded within 30 days.");
  await page.getByRole("button", { name: "Helpful", exact: true }).click();
  await page.goto(`/workspaces/${workspaceId}/usage`);
  await expect(page.getByText("Grounded questions", { exact: true })).toBeVisible();
  await expect(page.getByText("1", { exact: true })).toBeVisible();
  await page.setViewportSize({ width: 390, height: 844 });
  await page.screenshot({ path: "../e2e/screenshots/chat-mobile.png", fullPage: true });
  expect(errors).toEqual([]);
});
