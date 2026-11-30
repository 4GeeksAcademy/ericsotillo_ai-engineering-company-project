# Public website audit report

Evidence for phase 5 of the [plan](../plans/tasks.md) (T-34 to T-36). Each section states the tool, the date, the result and the decision taken on each finding.

Last updated: 2026-11-30

## Summary

| Check | Pages | Result | Criteria |
| --- | --- | --- | --- |
| W3C Nu HTML checker | 4 | 0 errors, 0 warnings | SEO-02 |
| Schema.org validator | 2 landing pages | 1 `Organization`, 0 errors, 0 warnings | SEO-03 |
| Lighthouse 13.6.0 (local, mobile) | 4 | Performance 99–100; Accessibility, Best practices and SEO 100 | A11Y-*, PERF-03 |
| Lighthouse 13.5.0 in Chrome DevTools (public Codespaces URL, mobile) | 4 | Performance 97–100; Accessibility and Best practices 100; SEO 63 because of a Codespaces header | PERF-01 |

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

## T-36 · Performance on the public URL

**PageSpeed Insights could not measure the site.** A public Codespaces port first shows GitHub's warning page for development ports, and a visitor must click to continue. PageSpeed Insights cannot click, so its run scored that warning page, not the Nexova pages. PERF-01 therefore uses the fallback the course allows: Lighthouse in Chrome DevTools on the same public URL, with a screenshot.

Lighthouse 13.5.0 in Chrome DevTools, Navigation mode, mobile (simulated Slow 4G and 4x CPU slowdown), on `https://bookish-space-orbit-66vxjjpw999f5x46-3000.app.github.dev/`, 2026-11-30. Each page name links to its full report.

| Page | Performance | Accessibility | Best practices | SEO |
| --- | --- | --- | --- | --- |
| [`/`](lighthouse-mobile-es-index.html) | 100 | 100 | 100 | 63 |
| [`/application.html`](lighthouse-mobile-es-application.html) | 99 | 100 | 100 | 63 |
| [`/en/`](lighthouse-mobile-en-index.html) | 100 | 100 | 100 | 63 |
| [`/en/application.html`](lighthouse-mobile-en-application.html) | 97 | 100 | 100 | 63 |

| Page | First Contentful Paint | Largest Contentful Paint | Total Blocking Time | Cumulative Layout Shift |
| --- | --- | --- | --- | --- |
| `/` | 1.4 s | 1.5 s | 0 ms | 0.001 |
| `/application.html` | 1.4 s | 1.7 s | 40 ms | 0 |
| `/en/` | 1.3 s | 1.4 s | 0 ms | 0.001 |
| `/en/application.html` | 1.4 s | 1.7 s | 120 ms | 0.078 |

![Lighthouse in Chrome DevTools: Performance 100 for /en/ on the public Codespaces URL](lighthouse-devtools-en-index.png)

Findings and the decision on each:

| Finding | Cause | Decision |
| --- | --- | --- |
| SEO 63 on the four pages | The only failing audit is "Page is blocked from indexing": Codespaces adds `X-Robots-Tag: noindex, nofollow` to every forwarded port. The pages carry no `noindex`, and the same audit passes locally (SEO 100 in T-35) | Kept: it comes from the hosting environment, not from the site |
| Cumulative Layout Shift 0.078 on `/en/application.html` | One shift of the form during the first paint, between 375 and 750 ms; the report gives no cause, and every filmstrip frame from 750 ms on is identical. Three new local runs of that page gave 0, the same as T-35 and as the Spanish form on Codespaces | Kept: not reproducible, and below the 0.1 "good" threshold |
| Cache, compression, render-blocking CSS, image delivery | Same causes as in T-35 | Kept, as in T-35 |

Lighthouse 13.5.0 also shows an "Agentic browsing" category, which is not part of the plan: 100 on three pages and 98 on `/en/application.html`, because of the same layout shift.

## How to repeat

From the repository root, serve the site without `-c-1`, then run Lighthouse on each page:

```bash
npx http-server uis/website -p 3000 -a 0.0.0.0
npx lighthouse@latest http://127.0.0.1:3000/ --form-factor=mobile --only-categories=performance,accessibility,best-practices,seo --output=html --output-path=./lighthouse-es-index.html
```

On the public URL (T-36): in Codespaces set port 3000 to Public, open its URL in an incognito window and continue past the warning page, then in DevTools open Lighthouse, choose Navigation mode and Mobile, and analyse the page. Set the port back to Private afterwards.

Local reports from the command line are not versioned; the four DevTools reports of T-36 are kept in this folder as evidence for PERF-01.
