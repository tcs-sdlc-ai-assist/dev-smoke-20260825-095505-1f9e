import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "../e2e",
  timeout: 45_000,
  reporter: [["list"], ["json", { outputFile: "e2e-results.json" }]],
  use: { baseURL: "http://127.0.0.1:3000", screenshot: "only-on-failure" },
  workers: 1,
});
