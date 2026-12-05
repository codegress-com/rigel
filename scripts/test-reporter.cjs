const fs = require("node:fs");
const path = require("node:path");

module.exports = async function* (source) {
  const files = new Set();
  for await (const event of source) {
    if (event.type === "test:pass") {
      if (event.data.file && event.data.details?.type !== "suite" && !event.data.skip && !event.data.todo) {
        files.add(path.relative(process.cwd(), event.data.file).split(path.sep).join("/"));
      }
      yield `pass ${event.data.name}\n`;
    } else if (event.type === "test:fail") {
      yield `fail ${event.data.name}: ${event.data.details?.error?.stack || "See test output"}\n`;
    } else if (event.type === "test:diagnostic") {
      yield `# ${event.data.message}\n`;
    } else if (event.type === "test:stdout" || event.type === "test:stderr") {
      yield event.data.message;
    }
  }
  const report = path.join(process.env.RIGEL_SCAN_REPORT_DIR, "tests.json");
  fs.writeFileSync(report, JSON.stringify({files: [...files].sort()}) + "\n", {flag: "wx"});
};
