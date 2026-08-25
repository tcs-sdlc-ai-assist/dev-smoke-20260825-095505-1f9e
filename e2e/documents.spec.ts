import { expect, test } from "@playwright/test";

async function createWorkspace(page: import("@playwright/test").Page, name: string): Promise<string> {
  await page.goto("/workspaces");
  await page.getByLabel("Workspace name").fill(name);
  await page.getByRole("button", { name: "Create workspace" }).click();
  const link = page.getByRole("link", { name: new RegExp(name) }).first();
  await expect(link).toBeVisible();
  return (await link.getAttribute("href"))!.split("/")[2];
}

test("uploads and renders a ready document through the live BFF", async ({ page }) => {
  const errors: string[] = [];
  page.on("console", message => { if (message.type() === "error") errors.push(message.text()); });
  page.on("pageerror", error => errors.push(error.message));
  const workspaceId = await createWorkspace(page, "Document E2E");
  await page.goto(`/workspaces/${workspaceId}/documents`);
  await expect(page.getByText("No documents have been uploaded yet.")).toBeVisible();
  await page.getByLabel("Upload document").setInputFiles({ name: "launch.txt", mimeType: "text/plain", buffer: Buffer.from("The launch date is April 12.") });
  const [response] = await Promise.all([page.waitForResponse(response => response.url().includes("/api/documents?") && response.request().method() === "POST"), page.getByRole("button", { name: "Upload document" }).click()]);
  expect(response.status()).toBe(201);
  await expect(page.getByRole("heading", { name: "launch.txt" }).first()).toBeVisible();
  await expect(page.getByRole("status")).toContainText("ready");
  expect(errors).toEqual([]);
});
