# Migration checklist

## Content comparison

- [x] Home features three starred GitHub projects; Projects contains all seven original GitHub project records and profile link.
- [x] All 36 published posts are grouped into the six exported categories, presented as modules with their own post lists.
- [x] The Home page and primary navigation make Projects and University Work distinct.
- [x] Glass-bubble styling applied across pages with a fine-pointer, reduced-motion-aware custom cursor.
- [x] WordPress WXR parsed: `omaryussuf.WordPress.2026-12-05.xml`.
- [x] All 4 published pages represented with original titles, slugs, dates and complete exported body HTML.
- [x] All 36 published posts represented with original titles, slugs, dates, categories, excerpts and complete exported body HTML.
- [x] Six categories represented with archive routes.
- [x] 123 attachment records retained in `src/data/content.json`.
- [x] 10 WordPress navigation records inspected; blank/default menu records were not treated as meaningful links.
- [x] Plugin/theme records were counted and retained for reference; published `pmb_design` patterns were not treated as portfolio posts or visitor pages, and private `pmb_content` records remain private.
- [x] Two private WordPress posts and two private `pmb_content` records are excluded from public site output; the source WXR is Git-ignored.
- [x] Internal links that point to known WXR entries are rewritten to the new static routes during rendering.
- [x] The empty Contact page receives a working email link, using the contact address from the preserved Home page content.
- [x] Full inventory available in `content-inventory.csv`; URL comparison available in `migration-report.md`.
- [ ] Recover the missing WordPress uploads and map them to local files. There are 82 embedded article/page image references; corresponding upload files were not supplied and network resolution prevented retrieval.

## Routes and SEO

- [x] Original page slugs and dated post paths retained in static routes (the old `/ay2u24` installation prefix is removed on the new domain).
- [x] Page titles, excerpts, canonical URLs, Open Graph tags and Person structured data generated.
- [x] `sitemap.xml` and `robots.txt` generated as static endpoints.
- [x] Branded `404.html` route added.
- [x] Static alias pages preserve the old `/ay2u24/` paths on the new host. GitHub Pages cannot redirect the original university hostname itself.
- [ ] Confirm the final GitHub repository/domain before publishing. Workflow currently targets the `omar-fy.github.io` root domain inferred from the original site menu.

## Deployment and QA

- [x] Astro static output configured.
- [x] GitHub Pages Actions workflow added for `main`.
- [x] Clean `npm ci --offline` and production build succeeded; CI will install from npm on GitHub Actions.
- [x] Static route, asset, alt-text and SEO checks passed; browser checks covered desktop/mobile layout, navigation, contact and dated article with no console errors.
- [x] Static `/ay2u24/` meta-refresh aliases generated for the old URL paths on the new domain.
- [ ] After deployment, verify live GitHub Pages responses and remote image availability.
- [ ] Deployment has not been performed from this workspace.
