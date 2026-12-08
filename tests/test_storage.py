"""Exercise the browser-local preset against a small local app."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import subprocess
import tempfile
from threading import Thread
import unittest

from rigel.change import add_change, approval, fingerprint, one_change
from rigel.storage import run_storage, STORAGE_CASES
from rigel.visual import visual

PAGE = """<!doctype html><meta charset="utf-8">
<button id="first">first</button><button id="second">second</button><button id="rejected">rejected</button>
<output id="data"></output><p role="alert" hidden>Could not save your work.</p>
<script>
const data = document.querySelector("#data");
function read() {
    try { return JSON.parse(localStorage.getItem("items")) || {}; } catch { return {}; }
}
function normalize(items) {
    return Object.fromEntries(Object.entries(items).filter(([, value]) =>
      typeof value === "number" || (typeof value === "string" &&
        Number.isFinite(Date.parse(value)) && new Date(value).toISOString() === value)));
}
function display() { data.textContent = JSON.stringify(normalize(read())); }
for (const name of ["first", "second", "rejected"]) {
    document.getElementById(name).onclick = async () => {
        await navigator.locks.request("items", () => {
            try { localStorage.setItem("items", JSON.stringify({...normalize(read()), [name]: 1})); }
            catch { document.querySelector("[role=alert]").hidden = false; }
            display();
        });
        document.body.dataset.settled = "true";
    };
}
display();
</script>"""

ADAPTER = """
module.exports = {
  errorSelector: '[role="alert"]',
  expected: { reopen: {first: 1}, malformed: {},
    impossible_date: {first: "2026-02-28T00:00:00.000Z"}, overlapping_write: {first: 1, second: 1} },
  ready: page => page.locator("#data").waitFor(),
  read: async page => JSON.parse(await page.locator("#data").innerText()),
  seed: (page, scenario) => page.evaluate(scenario => {
    const data = scenario === "malformed" ? "[" : JSON.stringify(scenario === "impossible_date" ?
      {first: "2026-02-28T00:00:00.000Z", second: "2026-02-31T00:00:00.000Z"} : {});
    localStorage.setItem("items", data);
  }, scenario),
  submit: (page, action) => page.locator("#" + action).click(),
  holdWrites: async first => {
    await first.evaluate(() => new Promise(resolve => {
      void navigator.locks.request("items", () => new Promise(release => {
        window.releaseTestLock = release;
        resolve();
      }));
    }));
    return {
      waitForBoth: () => first.waitForFunction(async () => (await navigator.locks.query()).pending.length === 2),
      release: () => first.evaluate(() => window.releaseTestLock())
    };
  },
  settle: (...pages) => Promise.all(pages.map(page => page.locator("[data-settled=true]").waitFor())),
  rejectWrites: page => page.evaluate(() => {
    Storage.prototype.setItem = () => { throw new DOMException("Test failure", "QuotaExceededError"); };
  })
};
"""


@unittest.skipUnless(os.environ.get("RIGEL_TEST_PLAYWRIGHT"), "set RIGEL_TEST_PLAYWRIGHT to run Chromium")
class StorageBrowserTests(unittest.TestCase):
    def test_runs_and_binds_the_five_cases(self):
        with tempfile.TemporaryDirectory(prefix="rigel browser storage ") as directory:
            root = Path(directory).resolve()
            (root / ".rigel").mkdir()
            (root / ".rigel/project.json").write_text("{}")
            (root / "app").mkdir()
            (root / "app/index.html").write_text(PAGE)
            adapter = root / "adapter.cjs"
            adapter.write_text(ADAPTER)

            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=Rigel Test", "-c", "user.email=fixture@example.invalid", *args],
                    cwd=root, text=True,
                ).strip()

            git("init", "--quiet")
            git("add", "adapter.cjs", "app", ".rigel/project.json")
            git("commit", "--quiet", "-m", "Set browser fixture")
            identifier = "store-items"
            add_change(root, identifier, strict=False)
            change = one_change(root, identifier)
            (change / "spec.md").write_text("# Storage\n\nVisual impact: none\nPersistence: browser-local\n")
            visual(root, identifier, "none", None, None, None)
            approval(root, identifier, None, False)
            approval(root, identifier, fingerprint(change), False)
            httpd = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=root / "app"))
            server = Thread(target=httpd.serve_forever, daemon=True)
            server.start()
            try:
                url = f"http://127.0.0.1:{httpd.server_port}"
                kit = Path(os.environ["RIGEL_TEST_PLAYWRIGHT"])
                result = run_storage(root, identifier, url, adapter, kit)
                self.assertEqual(result, 0, (change / "implemented-ui/storage.log").read_text())
                data = json.loads((change / "implemented-ui/storage-evidence.json").read_text())
                self.assertEqual(data["revision"], git("rev-parse", "HEAD"))
                for case in STORAGE_CASES:
                    self.assertTrue(data[case]["passed"])
                    self.assertTrue(data[case]["sha256"])
            finally:
                httpd.shutdown()
                httpd.server_close()
                server.join()
