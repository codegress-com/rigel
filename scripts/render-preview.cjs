const fs = require("node:fs/promises");
const http = require("node:http");
const path = require("node:path");

async function validate(page, steps, baseline = false, capture = null) {
  for (const step of steps) {
    const target = page.locator(step.selector);
    switch (step.action) {
      case "capture":
        await target.waitFor({state: "visible"});
        await capture(step.value);
        break;
      case "text":
        await target.waitFor({state: "visible"});
        if (!(await target.innerText()).includes(step.value)) throw Error(`Unexpected text: ${step.selector}`);
        break;
      case "count":
        if (await target.count() !== step.value) throw Error(`Unexpected count: ${step.selector}`);
        break;
      case "visible_count":
        if (await page.locator(step.selector).filter({visible: true}).count() !== step.value) throw Error(`Unexpected visible count: ${step.selector}`);
        break;
      case "visible":
        await target.waitFor({ state: "visible" });
        break;
      case "hidden":
        await target.waitFor({ state: "hidden" });
        break;
      default:
        if (baseline) throw Error("Baseline steps must be assertions.");
        if (step.action === "click") await target.click();
        else if (step.action === "fill") await target.fill(step.value);
        else if (step.action === "select") await target.selectOption(step.value);
        else throw Error(`Unknown preview action: ${step.action}`);
    }
  }
}

async function checkPage(page, errors, option, viewport) {
  if (errors.length || await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)) {
    throw Error(`Broken ${viewport} preview ${option}: ${errors.join(", ") || "horizontal overflow"}`);
  }
}

async function main(ui, kit) {
  const { chromium } = require(kit);
  const plan = JSON.parse(await fs.readFile(path.join(ui, "preview-plan.json"), "utf8"));
  const types = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".json": "application/json",
    ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".webp": "image/webp", ".woff2": "font/woff2" };
  const server = http.createServer(async (req, res) => {
    try {
      const pathname = decodeURIComponent(new URL(req.url, "http://localhost").pathname);
      const file = path.resolve(ui, "." + pathname);
      if (!file.startsWith(ui + path.sep) || await fs.realpath(file) !== file) throw Error("Invalid file");
      const data = await fs.readFile(file);
      res.setHeader("Content-Type", types[path.extname(file)] || "application/octet-stream");
      res.end(data);
    } catch {
      res.writeHead(404).end();
    }
  });
  await new Promise(resolve => server.listen(0, "127.0.0.1", resolve));
  const origin = `http://127.0.0.1:${server.address().port}`;
  let browser;
  try {
    try { browser = await chromium.launch(); }
    catch (error) {
      console.error(/Executable doesn't exist/.test(error.message) ? "Chromium binary is missing. Run playwright install chromium." : "Chromium launch failed.");
      error.exitCode = 3;
      throw error;
    }
    for (const [index, option] of plan.options.entries()) {
      for (const [label, viewport] of [["desktop", {width: 1440, height: 1000}], ["mobile", {width: 390, height: 844}]]) {
        const page = await browser.newPage({viewport, serviceWorkers: "block"});
        page.setDefaultTimeout(5000);
        const errors = [];
        page.on("pageerror", error => errors.push(error.message));
        await page.route("**/*", route => new URL(route.request().url()).origin === origin
          ? route.continue() : route.abort());
        const response = await page.goto(`${origin}/${option.split("/").map(encodeURIComponent).join("/")}`);
        if (!response?.ok()) throw Error(`Cannot open ${option}`);
        const styles = await page.evaluate(() => Array.from(document.styleSheets, sheet => sheet.href));
        if (!styles.includes(`${origin}/${plan.stylesheet.split("/").map(encodeURIComponent).join("/")}`)) {
          throw Error(`Shared stylesheet missing in ${option}`);
        }
        await validate(page, plan.baseline, true);
        const primary = page.locator(plan.primary.selector);
        async function checkRecord() {
          if (plan.primary.record) {
            const record = page.locator(plan.primary.record);
            await record.waitFor({state: "visible"});
            if (!await primary.evaluate((node, selector) => {
              const owner = document.querySelector(selector);
              return Boolean(owner?.matches("article,li,tr,[data-rigel-record]") && owner.contains(node));
            }, plan.primary.record)) throw Error("The primary state must belong to its stable task record.");
          } else if (await primary.evaluate(node => Boolean(node.closest('output,[role="status"],[role="alert"],[aria-live]')))) {
            throw Error("Identify the stable task record with primary.record to distinguish it from transient feedback.");
          }
        }
        await checkRecord();
        await validate(page, [{action: "text", selector: plan.primary.selector, value: plan.primary.before}], true);
        const before = await primary.innerText();
        await checkPage(page, errors, option, label);
        const capture = path.join(ui, "rendered", `option-${index + 1}-${label}`);
        await page.screenshot({path: capture + ".png", animations: "disabled"});
        await validate(page, plan.journey, false, async label => {
          await checkPage(page, errors, option, viewport);
          await page.screenshot({path: capture + "-" + label + ".png", animations: "disabled"});
        });
        await checkRecord();
        await validate(page, [{action: "text", selector: plan.primary.selector, value: plan.primary.after}], true);
        if (before === await primary.innerText()) throw Error("The primary task record did not change.");
        await checkPage(page, errors, option, label);
        await page.screenshot({path: capture + "-outcome.png", animations: "disabled"});
        await page.close();
      }
    }
  } finally {
    try { await browser?.close(); } finally { server.close(); }
  }
}

main(process.argv[2], process.argv[3]).catch(error => {
  console.error(error.message);
  process.exitCode = error.exitCode || 1;
});
