import { cp, rm, readdir, readFile, mkdir, stat, writeFile } from "node:fs/promises";
import { join, dirname } from "node:path";
import { checkPages } from "./check-pages";

// Never upload the Worker bundle: Pages serves only this validated static directory.
await rm("dist/pages", { recursive: true, force: true });
// Lovable writes the client build to dist/client; elsewhere (CI, local) Nitro uses .output/public.
const exists = (path: string) => stat(path).catch(() => null);
const source = (await exists("dist/client")) ? "dist/client" : ".output/public";
await cp(source, "dist/pages", { recursive: true });
for (const file of ["_headers", "_redirects", ".lovable", "_worker.js"]) {
  await rm(`dist/pages/${file}`, { recursive: true, force: true });
}
// Images are versioned in public/__l5e. Lovable is only queried for one that is not there yet
// (added in the editor since the last import).
for (const file of (await readdir("src/assets")).filter((name) => name.endsWith(".asset.json"))) {
  const pointer = JSON.parse(await readFile(join("src/assets", file), "utf8")) as {
    url: string;
    size: number;
    content_type: string;
  };
  if (!/^\/__l5e\/assets-v1\/[^/]+\/[^/]+$/.test(pointer.url))
    throw new Error(`Unsafe asset URL: ${file}`);
  const destination = join("dist/pages", pointer.url);
  if ((await exists(destination))?.size === pointer.size) continue;
  const response = await fetch(
    `https://ocnp-odoo-community-for-non-profit.lovable.app${pointer.url}`,
    { signal: AbortSignal.timeout(30000) },
  );
  if (!response.ok || !response.headers.get("content-type")?.startsWith(pointer.content_type))
    throw new Error(`Asset unavailable: ${file}`);
  const bytes = new Uint8Array(await response.arrayBuffer());
  if (bytes.length !== pointer.size) throw new Error(`Incomplete asset: ${file}`);
  await mkdir(dirname(destination), { recursive: true });
  await writeFile(destination, bytes);
}
await checkPages();
