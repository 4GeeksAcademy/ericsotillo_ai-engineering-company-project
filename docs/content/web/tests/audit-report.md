# Public website audit report

Evidence for phase 5 of the [plan](../plans/tasks.md) (T-34 to T-36). Each section states the tool, the date, the result and the decision taken on each finding.

Last updated: 2026-11-30

## Summary

| Check | Pages | Result | Criteria |
| --- | --- | --- | --- |
| W3C Nu HTML checker | 4 | 0 errors, 0 warnings | SEO-02 |
| Schema.org validator | 2 landing pages | 1 `Organization`, 0 errors, 0 warnings | SEO-03 |
| Lighthouse 13.6.0 (local, mobile) | 4 | Performance 99–100; Accessibility, Best practices and SEO 100 | A11Y-*, PERF-03 |
| PageSpeed Insights (public URL, mobile) | 4 | Pending (T-36) | PERF-01 |

## T-34 · HTML and JSON-LD validation

- **W3C Nu HTML checker** (`https://validator.w3.org/nu/?out=json`): `index.html`, `application.html`, `en/index.html` and `en/application.html` return 0 messages.
- **Schema.org validator** (`https://validator.schema.org/validate`, page sent in the `html` field): both landing pages contain one `Organization` with 0 errors and 0 warnings; the `description` is in the page language and the URLs are plain.
- **Control**: a deliberately broken page (bad nesting, image without `alt`) returned 5 messages, and a misspelt property (`foundingDte`) returned 1 error, so both validators read what was sent.

## T-35 · Lighthouse

Lighthouse 13.6.0, mobile emulation, served locally with `http-server` and its default one-hour cache (not `-c-1`).

| Page | Performance | Accessibility | Best practices | SEO |
| --- | --- | --- | --- | --- |
| `/` | 100 | 100 | 100 | 100 |
| `/application.html` | 99 | 100 | 100 | 100 |
| `/en/` | 100 | 100 | 100 | 100 |
| `/en/application.html` | 100 | 100 | 100 | 100 |

| Page | First Contentful Paint | Largest Contentful Paint | Total Blocking Time | Cumulative Layout Shift |
| --- | --- | --- | --- | --- |
| `/` | 1.1 s | 1.1 s | 40 ms | 0.001 |
| `/application.html` | 1.1 s | 1.1 s | 110 ms | 0 |
| `/en/` | 1.1 s | 1.1 s | 0 ms | 0.001 |
| `/en/application.html` | 1.1 s | 1.1 s | 90 ms | 0 |

Insights that do not lower any score, and the decision on each:

| Insight | Cause | Decision |
| --- | --- | --- |
| Short cache lifetime, no text compression | `http-server` serves `max-age=3600` without gzip | Kept: the serving command is fixed by INV-04; a production host would set both |
| Render-blocking stylesheet (about 250 ms estimated) | The single 30 KB `css/styles.css` | Kept: inlining critical CSS adds a build step for a page already at 99–100 |
| Image delivery (59 KiB estimated) | On a high-density mobile screen the browser picks the 1280px services photo | Kept: an extra intermediate size is optional polish |
| Unminified JavaScript (3 KiB) | `validation.js` is served as written | Kept: there is no build step (INV-04) and the file stays readable |

No finding required a code change.

## T-36 · PageSpeed Insights

Pending: run on the public Codespaces URL (port 3000 set to Public) for the four pages, mobile strategy. Target: at least 80, ideally 90 (PERF-01).

## How to repeat

From the repository root, serve the site without `-c-1`, then run Lighthouse on each page:

```bash
npx http-server uis/website -p 3000 -a 0.0.0.0
npx lighthouse@latest http://127.0.0.1:3000/ --form-factor=mobile --only-categories=performance,accessibility,best-practices,seo --output=html --output-path=./lighthouse-es-index.html
```

Lighthouse reports are not versioned (about 500 KB each); this file keeps their results.
