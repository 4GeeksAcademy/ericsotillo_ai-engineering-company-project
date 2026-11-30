# Tasks: Nexova public website

The *order*: atomic tasks, each with one verifiable result. They implement [plan.md](plan.md) and are verified against [spec.md](spec.md).

- Task IDs are stable. Each commit cites the task it completes (`feat(website): add hero section (T-08)`).
- This file holds no status: completed work is recorded in the commit history and summarised in [progress.md](../../../../memory-bank/progress.md).
- One branch per phase, created from `feature/public-website` and merged back through a pull request.
- If verification fails, go back to the layer at fault: wrong behaviour → spec; wrong approach → plan; wrong split → tasks.

## Phase 1 · Brand and design system (`feature/website-landing`)

| ID | Task | Verifies |
| --- | --- | --- |
| T-01 | Create `docs/brand/brand-identity.md` with palette, typography, logo usage, imagery rules and tone, from the design-intelligence proposal, and the folder README | BRD-01, A11Y-03 |
| T-02 | Draw the Nexova logo (symbol and wordmark) in SVG (Scalable Vector Graphics); masters in `docs/brand/logo/`, approved by the developer | BRD-01 |
| T-03 | Draw the three service icons and the favicon in SVG | BRD-01, SEO-05 |
| T-04 | Select up to two free-licence photos, record source, author and licence, and export them as WebP | BRD-02, PERF-02 |
| T-37 | Add the light palette, its verified contrast and the theme rules to the brand guide | THM-06, A11Y-03 |
| T-05 | Add the brand colours (CSS (Cascading Style Sheets) variables for both themes), fonts (self-hosted WOFF2 (Web Open Font Format 2) files) and aurora keyframes as theme tokens in `src/input.css` | INV-02, BRD-01, PERF-01, THM-06 |

## Phase 2 · Landing page in Spanish (`feature/website-landing`)

| ID | Task | Verifies |
| --- | --- | --- |
| T-06 | Create `index.html` with the document head: language, title, description, favicon, stylesheet and JSON-LD (JavaScript Object Notation for Linked Data) | SEO-01, SEO-03, SEO-05 |
| T-07 | Add the skip link and the header with logo and navigation | LND-02, LND-03, A11Y-02 |
| T-08 | Add the mobile menu button and `nav.js` | LND-04, LND-05, LND-06 |
| T-38 | Add the theme button, the inline head script and `theme.js` | THM-01 to THM-05 |
| T-09 | Add the hero section | LND-01, LND-07 |
| T-10 | Add the services section | LND-08 |
| T-11 | Add the why Nexova section | LND-09 |
| T-12 | Add the talent section | LND-10 |
| T-13 | Add the contact section | LND-11 |
| T-14 | Add the footer | LND-12 |
| T-15 | Review the landing page at 375, 768 and 1280px, with the keyboard and with the interface review skill; fix the findings | A11Y-01, A11Y-03, A11Y-05, INV-02 |

## Phase 3 · Registration form in Spanish (`feature/website-form`)

| ID | Task | Verifies |
| --- | --- | --- |
| T-16 | Create `application.html` with head, header, footer, heading and the notice for companies | SEO-01, FRM-01 |
| T-17 | Add the contact details fieldset | FRM-02, FRM-03, field contract |
| T-18 | Add the professional background fieldset | FRM-02, FRM-03, field contract |
| T-19 | Add the final details fieldset, the comments counter and the "Send" and "Clear" buttons | FRM-02, FRM-03, VAL-08 |
| T-20 | Style the form states: focus, error and success | A11Y-01, A11Y-04 |
| T-21 | Create `validation.js` with the message dictionary, the `showError` / `clearError` pair and the event wiring (`blur`, `change`, `input`) | VAL-10, VAL-12 to VAL-15, I18N-02 |
| T-22 | Validate full name, email and phone | VAL-01, VAL-02, VAL-03 |
| T-23 | Validate the selects, years of experience and availability | VAL-04, VAL-05, VAL-06 |
| T-24 | Validate LinkedIn, comments and the data policy | VAL-07, VAL-08, VAL-09 |
| T-25 | Handle submission: set `novalidate`, validate every field, focus the first error with its label visible, show the success message | VAL-11, VAL-16, FRM-08, FRM-10 |
| T-26 | Handle "Clear" | FRM-09 |
| T-27 | Withdrawn (2026-11-30): single-page form, no steps or review (plan, section 3) | |
| T-28 | Withdrawn (2026-11-30): single-page form, no steps or review (plan, section 3) | |
| T-29 | Review the form with the keyboard, a screen reader and the accessibility review skill; fix the findings | A11Y-01, A11Y-04, VAL-10 |

## Phase 4 · English version (`feature/website-english`)

| ID | Task | Verifies |
| --- | --- | --- |
| T-30 | Create `en/index.html` from the English briefing | I18N-01, INV-03 |
| T-31 | Create `en/application.html` from the English briefing | I18N-01, INV-03 |
| T-32 | Add the language switcher and `hreflang` links to the four pages | LND-13, SEO-04 |
| T-33 | Check twin structure: same `id`, `name` and option values on each pair | INV-03, I18N-02 |

## Phase 5 · Audit and delivery (`chore/website-audit`)

| ID | Task | Verifies |
| --- | --- | --- |
| T-34 | Validate the HTML (HyperText Markup Language) with the W3C (World Wide Web Consortium) validator and the JSON-LD with the Schema.org validator | SEO-03 |
| T-35 | Run Lighthouse on the four pages and fix the findings | A11Y-*, PERF-03 |
| T-36 | Serve the site on a public Codespaces URL and record the PageSpeed Insights score (or the DevTools Lighthouse fallback) | PERF-01 |
