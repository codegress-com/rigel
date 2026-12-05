const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const os = require("node:os");
const path = require("node:path");

async function main(url, kit, adapterPath) {
  const { chromium } = require(kit);
  const adapter = require(adapterPath);
  const profile = await fs.mkdtemp(path.join(os.tmpdir(), "rigel-storage-"));
  const origin = new URL(url).origin;
  let context;
  const launch = () => chromium.launchPersistentContext(profile, { serviceWorkers: "block" });
  async function open(page) {
    page.setDefaultTimeout(5000);
    await page.route("**/*", route => new URL(route.request().url()).origin === origin
      ? route.continue() : route.abort());
    const response = await page.goto(url);
    assert(response?.ok(), "The local application did not respond successfully.");
    await adapter.ready(page);
    return page;
  }
  async function expect(page, scenario) {
    assert.deepEqual(await adapter.read(page), adapter.expected[scenario], scenario);
  }
  try {
    context = await launch();
    let first = await open(context.pages()[0]);
    await adapter.seed(first, "empty");
    await first.reload();
    await adapter.ready(first);
    await adapter.submit(first, "first");
    await adapter.settle(first);
    await expect(first, "reopen");
    await context.close();
    context = await launch();
    first = await open(context.pages()[0]);
    await expect(first, "reopen");
    console.log("PASS reopen");

    for (const scenario of ["malformed", "impossible_date"]) {
      await adapter.seed(first, scenario);
      await first.reload();
      await adapter.ready(first);
      await expect(first, scenario);
      console.log("PASS " + scenario);
    }

    await adapter.seed(first, "empty");
    await first.reload();
    await adapter.ready(first);
    const second = await open(await context.newPage());
    const barrier = await adapter.holdWrites(first, second);
    try {
      await Promise.all([adapter.submit(first, "first"), adapter.submit(second, "second")]);
      await barrier.waitForBoth();
    } finally { await barrier.release(); }
    await adapter.settle(first, second);
    for (const page of [first, second]) {
      await page.reload();
      await adapter.ready(page);
      await expect(page, "overlapping_write");
    }
    console.log("PASS overlapping_write");

    const prior = await adapter.read(first);
    await adapter.rejectWrites(first);
    await adapter.submit(first, "rejected");
    const error = first.locator(adapter.errorSelector);
    await error.waitFor({state: "visible"});
    const bounds = await error.boundingBox();
    assert(bounds?.width > 20 && bounds.height > 6, "The save error is visually hidden.");
    assert.deepEqual(await adapter.read(first), prior, "The app reported data that was not saved.");
    console.log("PASS write_error");
  } finally {
    try { await context?.close(); } finally { await fs.rm(profile, {recursive: true, force: true}); }
  }
}

main(...process.argv.slice(2)).catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
