import { QueryClient } from "@tanstack/react-query";
import { createRouter } from "@tanstack/react-router";
import { describe, expect, it } from "vitest";
import { routeTree } from "@/routeTree.gen";
import { pagePaths, OCNP_VERSION, RELEASE_TARGET } from "@/lib/content";
import { filterCatalog } from "@/lib/feature-catalog";
import { sitemapStaticPaths, sitemapXML } from "@/lib/sitemap";

describe("OCNP delivery rules", () => {
  it("keeps OCNP aligned with Odoo 19 and the first release planned for Q1 2027", () => {
    expect(OCNP_VERSION).toBe("19");
    expect(RELEASE_TARGET).toBe("Premier trimestre 2027");
  });
  it("includes every public page and excludes the not-found page and XML endpoint", () => {
    const router = createRouter({ routeTree, context: { queryClient: new QueryClient() } });
    expect(sitemapStaticPaths(router)).toEqual([...pagePaths].sort());
  });
  it("omits invented modification dates and rejects unsafe paths", () => {
    expect(sitemapXML("https://ocnp.maghen.org", [{ path: "/" }])).not.toContain("lastmod");
    expect(() => sitemapXML("https://ocnp.maghen.org", [{ path: "//external.test" }])).toThrow();
  });
  it("distinguishes the announced OCNP additions from Community and OCA", () => {
    const additions = filterCatalog("", "Ajouts OCNP").map((item) => item.title);
    expect(additions).toContain("Comptabilité complète et plan associatif");
    expect(additions).toContain("Signature électronique des documents");
    expect(additions).toContain("RH : salariés, bénévoles, stagiaires, réserve civique");
    expect(filterCatalog("", "Modules OCA").length).toBeGreaterThan(0);
    expect(filterCatalog("", "Modules OCA").every((item) => item.origin === "Modules OCA")).toBe(
      true,
    );
  });
  it("combines module search, origin and domain without losing accent-insensitive matching", () => {
    const result = filterCatalog("signature", "Ajouts OCNP", "Finance");
    expect(result.map((item) => item.title)).toEqual(["Signature électronique des documents"]);
    expect(filterCatalog("reserve civique", "Ajouts OCNP", "Équipes")).toHaveLength(1);
    expect(filterCatalog("zz-unfindable")).toHaveLength(0);
  });
});
