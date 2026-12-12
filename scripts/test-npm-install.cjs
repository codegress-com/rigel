"use strict";

const assert = require("node:assert/strict");
const { spawnSync } = require("node:child_process");
const { existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } = require("node:fs");
const { tmpdir } = require("node:os");
const { join } = require("node:path");

const temp = mkdtempSync(join(tmpdir(), "rigel package test "));
const prefix = join(temp, "global install");
const workspace = join(temp, "test workspace");
const skillsRoot = join(temp, "agent home");
const env = { ...process.env, npm_config_prefix: prefix, npm_config_cache: join(temp, "npm-cache") };
const npmCli = process.env.npm_execpath;
const modulePath = process.platform === "win32" ? ["node_modules"] : ["lib", "node_modules"];
const launcher = join(prefix, ...modulePath, "@codegress", "rigel", "bin", "rigel.cjs");
const agentSkill = join(skillsRoot, ".agents", "skills", "rgx-status", "SKILL.md");
const claudeSkill = join(skillsRoot, ".claude", "skills", "rgx-status", "SKILL.md");

function run(args, cwd = workspace, expected = 0) {
  const result = spawnSync(process.execPath, args, { cwd, env, encoding: "utf8" });
  if (result.error) throw result.error;
  assert.equal(result.status, expected, `${args.join(" ")}\n${result.stdout}\n${result.stderr}`);
  return result;
}

try {
  assert.ok(npmCli, "Run this test with npm run test:package");
  mkdirSync(workspace);
  const repo = join(__dirname, "..");
  const manifest = require("../package.json");
  const pythonVersion = readFileSync(join(repo, "pyproject.toml"), "utf8").match(/^version = "([^"]+)"/m)[1];
  // npm uses the alfa channel suffix. Python uses the equivalent PEP 440 spelling.
  const expectedPythonVersion = manifest.version.replace(/-alfa$/, "a0");
  assert.equal(pythonVersion, expectedPythonVersion, "Keep the npm and Python versions aligned");
  if (manifest.version.endsWith("-alfa")) {
    assert.equal(manifest.publishConfig.tag, "alfa", "Keep prereleases on the alfa dist-tag");
  }
  const [{ filename, files }] = JSON.parse(run([
    npmCli, "pack", "--ignore-scripts", "--json", "--pack-destination", temp,
  ], repo).stdout);
  for (const required of ["LICENSE", "bin/rigel.py", "docs/install.md", "scripts/render-preview.cjs"]) {
    assert.ok(files.some(({ path }) => path === required), `Missing ${required} from archive`);
  }
  assert.ok(!files.some(({ path }) => path.includes("__pycache__") || path.startsWith("tests/")));
  const setup = [npmCli, "exec", "--yes", "--package", join(temp, filename), "--", "rigel", "setup",
    "--skills-root", skillsRoot];
  run([...setup, "--dry-run"]);
  assert.ok(!existsSync(skillsRoot));
  assert.ok(!existsSync(launcher));
  run(setup);
  assert.ok(existsSync(agentSkill));
  assert.ok(existsSync(claudeSkill));
  const commandShim = process.platform === "win32" ? join(prefix, "rigel.cmd") : join(prefix, "bin", "rigel");
  assert.ok(existsSync(commandShim));
  assert.match(run([launcher, "contract", "2"]).stdout, /contract: 2/);
  assert.match(run([launcher, "contract", "1"], workspace, 2).stderr, /same installation source/);
  assert.match(readFileSync(agentSkill, "utf8"), /rigel contract 2/);
  const profiles = run([launcher, "profiles"]).stdout;
  for (const profile of ["web/nextjs", "web/vanilla", "mobile/expo", "desktop/tauri"]) assert.ok(profiles.includes(profile));
  run([launcher, "prepare", "draft", "first-app", "--root", workspace]);
  assert.ok(existsSync(join(workspace, ".rigel", "drafts", "first-app", "brief.md")));
  const product = join(temp, "product workspace");
  mkdirSync(product);
  assert.match(run([launcher, "init", "--root", product]).stdout, /rgx-new/);
  assert.ok(existsSync(join(product, ".rigel", "brief.md")));
  assert.ok(!existsSync(join(product, ".rigel", "project.json")));
  assert.ok(existsSync(join(skillsRoot, ".agents", "skills", "rgx-roadmap", "SKILL.md")));
  assert.ok(!existsSync(join(skillsRoot, ".agents", "skills", "rgx-change", "SKILL.md")));
  const singleAgent = join(temp, "claude only");
  run([launcher, "setup", "--skills-only", "--agent", "claude", "--skills-root", singleAgent]);
  assert.ok(!existsSync(join(singleAgent, ".agents")));
  assert.ok(existsSync(join(singleAgent, ".claude", "skills", "rgx-status", "SKILL.md")));
  const custom = "\nLocal edit to preserve.\n";
  writeFileSync(claudeSkill, custom, { flag: "a" });
  const blocked = run([launcher, "setup", "--skills-only", "--skills-root", skillsRoot], workspace, 2);
  assert.match(blocked.stderr, /rgx-status/);
  assert.ok(readFileSync(claudeSkill, "utf8").endsWith(custom));

  console.log(`Verified npm package installation on ${process.platform}.`);
} finally {
  rmSync(temp, { recursive: true, force: true });
}
