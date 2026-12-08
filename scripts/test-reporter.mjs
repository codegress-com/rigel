import fs from "node:fs";
import path from "node:path";

export default async function* collect(source) {
  const files = new Set();
  const tests = [];
  for await (const event of source) {
    if (event.type === "test:pass") {
      const {file: sourceFile, name, details, skip, todo} = event.data;
      if (sourceFile && details?.type !== "suite" && !skip && !todo) {
        const file = path.relative(process.cwd(), sourceFile).split(path.sep).join("/");
        // Node emits a passing synthetic event for the file itself when the
        // name filter matches no tests or the file defines none.
        const fileEvent = [file, "./" + file, sourceFile, path.basename(file)].includes(name);
        if (!fileEvent) {
          files.add(file);
          tests.push({file, name});
        }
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
  fs.writeFileSync(report, JSON.stringify({files: [...files].sort(), tests}) + "\n", {flag: "wx"});
}
