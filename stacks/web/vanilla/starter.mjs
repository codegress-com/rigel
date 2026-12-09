import { mkdir, writeFile } from "node:fs/promises";
import { join } from "node:path";

const name = process.argv[2];
if (!/^[a-z][a-z0-9-]{0,62}$/.test(name)) throw new Error("Supply a project slug.");
await mkdir(join(name, "public"), { recursive: true });

const files = {
  "package.json": JSON.stringify({ name, private: true, type: "module", scripts: { test: "node --test" } }, null, 2),
  "public/index.html": `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${name}</title></head><body><main><h1>${name}</h1></main><script type="module" src="/app.js"></script></body></html>`,
  "public/app.js": "// Implement the first approved journey here.",
  ".gitignore": "node_modules/\ncoverage/",
  "server.mjs": `import { readFile } from "node:fs/promises";
import { createServer } from "node:http";
import { pathToFileURL } from "node:url";

const pages = new Map([
  ["/", ["index.html", "text/html; charset=utf-8"]],
  ["/app.js", ["app.js", "text/javascript; charset=utf-8"]],
]);

export function createApp() {
  return createServer(async (request, response) => {
    const page = pages.get(request.url);
    if (!page || request.method !== "GET") {
      response.writeHead(404).end("Not found");
      return;
    }
    try {
      const [file, type] = page;
      const body = await readFile(new URL("./public/" + file, import.meta.url));
      response.writeHead(200, { "Content-Type": type, "X-Content-Type-Options": "nosniff" }).end(body);
    } catch (error) {
      console.error(error.message);
      response.writeHead(500).end("Could not load the page.");
    }
  });
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const app = createApp();
  app.listen(Number(process.env.PORT ?? 3000), "127.0.0.1", () => {
    console.log("Open http://127.0.0.1:" + app.address().port);
  });
}`,
};
for (const [file, content] of Object.entries(files)) {
  await writeFile(join(name, file), content + "\n", { flag: "wx" });
}
