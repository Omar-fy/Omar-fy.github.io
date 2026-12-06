# Omar Yussuf — Creative Computing Archive

A static Astro migration of Omar Yussuf's WordPress site, art-directed as a cloudy duotone portfolio with editorial typography, custom project media viewers and a hand-drawn identity mark.

## What's here

- 4 published WordPress pages and all 36 published posts, with original titles, slugs, dates, categories, excerpts and full exported body HTML preserved in `src/data/content.json`.
- Retained page slugs and dated WordPress post paths, plus a journal index, category indexes, sitemap, robots file and branded 404 page.
- A three-page primary structure: Home (`/`) with three featured GitHub projects, Projects (`/projects/`) with all seven extracted repositories, and University Work (`/university-work/`) with all six module categories and their posts.
- Supplied artwork remains organised in `public/assets/`; the site identity mark and favicon are original SVG artwork, not icon-pack branding.
- A searchable CSV content inventory, asset inventory and URL migration report.
- GitHub Actions workflow that builds and deploys to GitHub Pages on pushes to `main`.

## Run locally

Requires Node.js 22 or later and npm.

```sh
npm ci
npm run dev
```

Open the local address printed by Astro. To make a production build locally:

```sh
npm run build
npm run preview
```

## Connect a GitHub repository

The export links to `https://omar-fy.github.io/`, so this project is configured as a GitHub user site at the domain root (`SITE_URL=https://omar-fy.github.io`, `BASE_PATH=/`). This folder is its own Git repository and uses `https://github.com/Omar-fy/Omar-fy.github.io.git` as `origin`. In the repository settings, select **Settings → Pages → Build and deployment → Source → GitHub Actions**. To publish future changes, run from this folder:

```sh
git add .
git commit -m "Update portfolio site"
git push origin main
```

The included workflow runs for pushes to `main`; its deployment status and published URL appear in the Actions tab.

GitHub Actions packages the generated `dist` folder as a Pages artifact for deployment. This is an internal deployment step, not a file-upload feature on the website. Keep the workflow and set **Settings → Pages → Build and deployment → Source** to **GitHub Actions**.

If you instead use a repository project site such as `owner.github.io/repository-name/`, set `BASE_PATH: /repository-name/` in `.github/workflows/deploy.yml` and change `SITE_URL` to the final public origin. All site navigation and static assets use Astro's base URL.

## Portfolio structure

The primary navigation links to Home, Projects and University Work. Projects presents the seven repository links already published in the WordPress Projects page and links to the full [Omar-fy GitHub profile](https://github.com/Omar-fy). University Work groups all 36 published posts under the six WordPress categories; each module opens its own post list. `M01`–`M06` are display indexes ordered by category name, not official university module codes; the export did not contain module codes. The custom pointer is limited to fine-pointer devices and disabled for reduced-motion preferences; standard keyboard and touch navigation remain available.

## Custom domain

No separate custom domain was specified. To use one, add the domain in **Settings → Pages**, configure the DNS records GitHub lists for that domain, then add a `public/CNAME` file containing the domain name. Update `SITE_URL` in the workflow to `https://your-domain.example`. DNS configuration and certificate issuance must complete before the custom domain is live.

## Updating content

### Add a university post

Create a Markdown file under `src/content/university-posts/`, for example `src/content/university-posts/2026-river-study.md`:

```md
---
title: "River study"
date: "2026-12-06"
slug: "river-study"
module: "Creative Industries"
excerpt: "A short summary for the module and journal listings."
tags: ["research", "fieldwork"]
---

Write the post here. Markdown headings, links, lists, and images are supported.
```

The module must match a name in `src/data/modules.json`. Posts use the route `/YYYY/MM/DD/slug/` and appear automatically in the module page, journal, related category links, and sitemap.

### Add a module

Add its display name as a new string in `src/data/modules.json`, then use the exact same name in the post's `module` field. The module page appears even before it has posts. A sample post template is in `content-templates/university-post.md`.

To publish updates, commit and push to `main`; the Pages workflow rebuilds the site. You can edit or add Markdown files locally or in GitHub's file editor. For media, place the file in `public/assets/` and link to it from Markdown, such as `![Project image](/assets/university/river-study.jpg)`.

The source WXR is retained locally at `omaryussuf.WordPress.2026-12-05.xml` and is ignored by Git because it contains private WordPress records. If replacing it with a newer export, run `npm run import:wordpress` to regenerate the structured content, inventory, migration report and supplied asset copies. The importer preserves any extra names already in `src/data/modules.json`. Review the reports before committing. Private WXR records are excluded from public content data and deployment.

## Media and migration notes

The export lists 123 WordPress attachment records and embeds 82 image references in post/page content. The local project contains 520 graphics, primarily creator pixel icons, not the referenced WordPress uploads. This environment could not resolve the legacy media host, so those missing source images remain as their original external URLs in the preserved article HTML and are documented in `migration-report.md`. Add the original uploads to the site and remap those URLs to local files for a fully self-contained archive.

Posts retain their WXR dated paths (`/YYYY/MM/DD/slug/`) under the new GitHub domain, while the WordPress installation's `/ay2u24` subdirectory prefix is removed for the primary routes. Static meta-refresh alias pages under `/ay2u24/` also preserve those paths on the new host. Page slugs are retained. The migration report lists each legacy and new route. GitHub Pages cannot redirect traffic arriving at the old university hostname; that requires redirect support from the original host. Other unknown URLs receive the static `404.html`.

Contact page content was empty in WordPress. The email shown in the preserved Home page content is used as a functional email link. No form backend is configured.

## QA

A clean `npm ci` and `npm run build` have passed. Static output checks verified 49 primary pages, local links/assets, image alt attributes, SEO metadata, sitemap, robots file and all 36 dated posts. Browser checks covered desktop and mobile layouts, mobile navigation, the Contact link and a migrated article route with no console warnings/errors. The old upload media could not be fetched in this environment; resolve that limitation before claiming image completeness. Live deployment checks remain to be done after publishing.
