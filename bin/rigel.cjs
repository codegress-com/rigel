#!/usr/bin/env node
"use strict";

const { spawnSync } = require("node:child_process");
const { existsSync, mkdtempSync, rmSync } = require("node:fs");
const { homedir, tmpdir } = require("node:os");
const { basename, dirname, join, resolve } = require("node:path");
const { parseArgs } = require("node:util");

const root = dirname(__dirname);
const windows = process.platform === "win32";

function findPython() {
  const candidates = process.env.RIGEL_PYTHON
    ? [[process.env.RIGEL_PYTHON]]
    : windows
      ? [["py", "-3"], ["python"], ["python3"]]
      : [["python3"], ...["3.15", "3.14", "3.13", "3.12", "3.11"].map(
        (version) => [`python${version}`]
      ), ["python"]];
  for (const [command, ...args] of candidates) {
    const probe = spawnSync(command, [...args, "-c", "import sys; sys.exit(sys.version_info < (3, 11))"], {
      stdio: "ignore",
      windowsHide: true,
    });
    if (probe.status === 0) return [command, ...args];
  }
  throw new Error("Rigel requires Python 3.11 or newer. Install Python or set RIGEL_PYTHON to its executable.");
}

function runPython([command, ...args], cliArgs, quiet = false) {
  const result = spawnSync(command, [...args, join(__dirname, "rigel.py"), ...cliArgs], {
    stdio: quiet ? ["inherit", "ignore", "inherit"] : "inherit",
    env: { ...process.env, RIGEL_NPM_LAUNCHER: "1" },
  });
  if (result.error) throw result.error;
  return result.status ?? 1;
}

function npmCommand() {
  const nodeDirectory = dirname(process.execPath);
  const npmPath = process.env.npm_execpath;
  const candidates = [
    npmPath && basename(npmPath) === "npm-cli.js" ? npmPath : null,
    join(nodeDirectory, "node_modules", "npm", "bin", "npm-cli.js"),
    join(nodeDirectory, "..", "lib", "node_modules", "npm", "bin", "npm-cli.js"),
  ];
  const cli = candidates.find((candidate) => candidate && existsSync(candidate));
  if (cli) return [process.execPath, cli];
  if (!windows) return ["npm"];
  throw new Error("Could not locate npm. Use 'npm install -g @codegress/rigel' and then 'rigel setup --skills-only'.");
}

function installGlobally() {
  const [command, ...prefix] = npmCommand();
  const temp = mkdtempSync(join(tmpdir(), "rigel-package-"));
  try {
    const packed = spawnSync(command, [...prefix, "pack", "--ignore-scripts", "--json", "--pack-destination", temp], {
      cwd: root,
      encoding: "utf8",
    });
    if (packed.error) throw packed.error;
    if (packed.status !== 0) throw new Error(packed.stderr.trim() || "Unable to pack Rigel for global installation.");
    const [{ filename }] = JSON.parse(packed.stdout);
    const install = spawnSync(command, [
      ...prefix, "install", "--global", "--ignore-scripts", "--no-audit", "--no-fund", join(temp, filename),
    ], { stdio: "inherit" });
    if (install.error) throw install.error;
    if (install.status !== 0) {
      throw new Error("npm could not install Rigel globally. Check that the npm global prefix is writable.");
    }
  } finally {
    rmSync(temp, { recursive: true, force: true });
  }
}

function setup(args) {
  const { values } = parseArgs({
    args,
    options: {
      agent: { type: "string", default: "both" },
      "skills-only": { type: "boolean" },
      "skills-root": { type: "string", default: homedir() },
      "dry-run": { type: "boolean" },
      help: { type: "boolean", short: "h" },
    },
  });
  if (values.help) {
    console.log("Usage: rigel setup [--agent agents|claude|both] [--skills-only] [--skills-root <directory>] [--dry-run]");
    console.log("Install the Rigel command globally with npm and add skills to the selected agent directories.");
    console.log("Use --skills-only if the Rigel command is already installed.");
    return 0;
  }
  if (!["agents", "claude", "both"].includes(values.agent)) {
    throw new Error("Invalid --agent value. Choose agents, claude, or both.");
  }
  const python = findPython();
  const base = resolve(values["skills-root"]);
  const hosts = values.agent === "both" ? [".agents", ".claude"] : [`.${values.agent}`];
  const destinations = hosts.map((host) => join(base, host, "skills"));

  for (const destination of destinations) {
    const status = runPython(python, ["install-skills", destination, "--dry-run"], !values["dry-run"]);
    if (status !== 0) return status;
  }
  if (values["dry-run"]) return 0;
  if (!values["skills-only"]) installGlobally();
  for (const destination of destinations) {
    const status = runPython(python, ["install-skills", destination]);
    if (status !== 0) return status;
  }
  console.log("Open a new terminal to run 'rigel contract 2', then restart your coding agent and open 'rgx-status'.");
  return 0;
}

try {
  const args = process.argv.slice(2);
  process.exitCode = args[0] === "setup" ? setup(args.slice(1)) : runPython(findPython(), args);
} catch (error) {
  console.error(`Rigel: ${error.message}`);
  process.exitCode = 2;
}
