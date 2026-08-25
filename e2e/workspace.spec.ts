import { expect, test } from "@playwright/test";

test("creates a workspace through the live BFF", async ({ page }) => {
  const errors: string[] = [];
  page.on("console", message => { if (message.type() === "error") errors.push(message.text()); });
  page.on("pageerror", error => errors.push(error.message));
  await page.goto("/workspaces");
  await page.getByLabel("Workspace name").fill("E2E Research");
  const [response] = await Promise.all([page.waitForResponse(response => response.url().includes("/api/workspaces") && response.request().method() === "POST"), page.getByRole("button", { name: "Create workspace" }).click()]);
  expect(response.status()).toBe(201);
  await expect(page.getByRole("link", { name: /E2E Research/ }).first()).toBeVisible();
  await page.screenshot({ path: "../e2e/screenshots/workspace-desktop.png", fullPage: true });
  expect(errors).toEqual([]);
});
