import { expect, test } from "@playwright/test";

test("renders an empty workspace usage summary through the BFF", async ({ page }) => {
  const errors: string[] = [];
  page.on("console", message => { if (message.type() === "error") errors.push(message.text()); });
  page.on("pageerror", error => errors.push(error.message));
  await page.goto("/workspaces");
  await page.getByLabel("Workspace name").fill("Usage E2E");
  await page.getByRole("button", { name: "Create workspace" }).click();
  const link = page.getByRole("link", { name: /Usage E2E/ }).first(); await expect(link).toBeVisible();
  const workspaceId = (await link.getAttribute("href"))!.split("/")[2];
  await page.goto(`/workspaces/${workspaceId}/usage`);
  await expect(page.getByText("Ready documents")).toBeVisible();
  await expect(page.getByText("0 / 0")).toBeVisible();
  expect(errors).toEqual([]);
});
