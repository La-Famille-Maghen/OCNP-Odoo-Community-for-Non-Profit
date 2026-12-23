import { readFile, stat } from "node:fs/promises";
import { join } from "node:path";
import { canonicalPath, pagePaths, SHARE_IMAGE, SITE_URL } from "../src/lib/content";

export async function checkPages(directory = "dist/pages") {
  const fail = (message: string): never => {
    throw new Error(message);
  };
  const titles = new Set<string>();
  const knownPaths = new Set<string>([...pagePaths, "/404.html", "/sitemap.xml"]);
  for (const path of pagePaths) {
    const file = join(directory, path, "index.html");
    const html = await readFile(file, "utf8");
    if (!html.includes("<h1") || !html.includes('<html lang="fr"'))
      fail(`Missing content: ${path}`);
    const title = html.match(/<title>([^<]+)<\/title>/)?.[1];
    if (!title || titles.has(title)) fail(`Missing or duplicate title: ${path}`);
    titles.add(title);
    const canonical = [...html.matchAll(/<link\b[^>]*>/g)].filter(([tag]) =>
      tag.includes('rel="canonical"'),
    );
    if (
      canonical.length !== 1 ||
      !canonical[0]?.[0].includes(`href="${SITE_URL}${canonicalPath(path)}"`)
    )
      fail(`Wrong canonical: ${path}`);
    for (const [, attribute, raw] of html.matchAll(/\b(href|src)="([^"]+)"/g)) {
      if (!raw?.startsWith("/") || raw.startsWith("//")) continue;
      const target = raw.split(/[?#]/)[0];
      if (!target || target === "/") continue;
      if (knownPaths.has(target.replace(/\/$/, ""))) {
        if (attribute === "href" && !target.endsWith("/") && !target.includes("."))
          fail(`Redirecting link (missing /): ${path} -> ${target}`);
        continue;
      }
      const exists = await stat(join(directory, target)).catch(() => null);
      if (!exists) fail(`Broken ${attribute}: ${path} -> ${target}`);
    }
    if (!html.includes(SHARE_IMAGE)) fail(`Missing share image: ${path}`);
    const description = html.match(/name="description" content="([^"]*)"/)?.[1] ?? "";
    if (!description || description.length > 165) fail(`Description length: ${path}`);
  }
  await stat(join(directory, "img", "ocnp-partage.jpg"));
  const sitemap = await readFile(join(directory, "sitemap.xml"), "utf8");
  const urls = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map((match) => match[1]);
  if (urls.length !== pagePaths.length || new Set(urls).size !== pagePaths.length)
    fail("Sitemap count or duplicates");
  for (const path of pagePaths)
    if (!urls.includes(`${SITE_URL}${canonicalPath(path)}`)) fail(`Sitemap omitted ${path}`);
  if (sitemap.includes("<lastmod>")) fail("No authoritative page dates: omit lastmod");
  if (sitemap.includes("not-found") || sitemap.includes("lovable.app"))
    fail("Nonpublic URL in sitemap");
  const notFound = await readFile(join(directory, "404.html"), "utf8");
  if (!notFound.includes("noindex, follow") || !notFound.includes("Cette page est introuvable"))
    fail("Invalid 404");
  if ((await readFile(join(directory, "CNAME"), "utf8")).trim() !== "ocnp.maghen.org")
    fail("Wrong CNAME");
  await stat(join(directory, ".nojekyll"));
  if (
    !(await readFile(join(directory, "robots.txt"), "utf8")).includes(
      `Sitemap: ${SITE_URL}/sitemap.xml`,
    )
  )
    fail("Missing robots sitemap");
  console.log(
    `Pages ready: ${pagePaths.length} French pages, unique titles/canonicals, local links/assets, sitemap, 404, CNAME.`,
  );
}

if (import.meta.main) await checkPages();
