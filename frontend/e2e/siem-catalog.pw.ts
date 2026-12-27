import { expect, test } from "@playwright/test";

test("find endpoint, AWS and app sources from each setup screen", async ({ page }) => {
  await page.goto("/raw-logs");
  await page.getByRole("searchbox").fill("EDR Bitdefender");
  const product = page.getByLabel("Product", { exact: true });
  await expect(product.locator("optgroup option")).toHaveCount(1);
  await product.selectOption("bitdefender-gravityzone");
  await page.getByLabel("Scenario", { exact: true }).selectOption("malware-quarantined");
  await page.getByRole("button", { name: "Generate raw log" }).click();
  const output = page.getByLabel("Raw log output");
  await expect(output).toHaveValue(/addEvents/);
  const sample = JSON.parse(await output.inputValue());
  expect(sample.params.events[0].final_status).toBe("quarantined");
  expect(sample).not.toHaveProperty("_source_event");

  await page.goto("/simulations/new");
  await page.getByLabel("Find a source").fill("aws guard duty");
  await expect(product.locator("optgroup option")).toHaveCount(1);
  await product.selectOption("aws-guardduty");
  await page.getByLabel("Simulation name").fill("Cloud findings");
  await page.getByRole("checkbox", { name: /Repeated SSH attempts/ }).check();
  await page.getByRole("button", { name: "Continue" }).click();
  await expect(page.getByLabel("Transport", { exact: true })).toHaveValue("http_webhook");

  await page.goto("/lab");
  await page.getByLabel("Find a source").fill("vision one");
  const source = page.getByLabel("Source", { exact: true });
  await source.selectOption("trend-vision-one");
  await page.getByLabel("Ransomware behavior", { exact: true }).check();
  await page.getByLabel("Collector 1 payload format").selectOption("cef");
  await expect(page.getByLabel("Collector 1 payload format")).toHaveValue("cef");
  await source.selectOption("aws-guardduty");
  await expect(page.getByLabel("Collector 1 payload format")).toHaveValue("default");
  await expect(page.getByLabel("Collector 1 payload format").locator("option")).toHaveCount(2);

  await page.goto("/guides/proofpoint-tap/native");
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Proofpoint TAP");
  await page.getByRole("link", { name: "Generate raw log", exact: true }).last().click();
  await expect(product).toHaveValue("proofpoint-tap");
  await page.getByRole("button", { name: "Generate raw log" }).click();
  await expect(output).toHaveValue(/messagesBlocked/);
});
