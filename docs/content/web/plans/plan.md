# Plan: Nexova public website

The *how*: decisions between alternatives and their reasons. It implements [spec.md](spec.md) without repeating it; the work order is in [tasks.md](tasks.md).

Iteration-wide decisions already recorded in [techContext.md](../../../../memory-bank/techContext.md) › 5 (location in `uis/website/`, twin pages for Spanish and English, Tailwind CSS through its command-line tool with a versioned stylesheet) are not repeated here.

Each decision: **Decision** · Reason · Requirements it serves.

## 1. Files

```text
uis/website/
├── index.html            landing (es)
├── application.html      registration (es)
├── en/
│   ├── index.html        landing (en)
│   └── application.html  registration (en)
├── validation.js         validation rules and messages (es, en)
├── form-steps.js         steps, review and submission flow
├── nav.js                mobile menu
├── img/                  logo, icons, photos, favicon (copies from docs/brand/)
├── src/input.css         Tailwind entry and brand theme
└── css/styles.css        generated
```

- **Shared scripts at the site root, loaded with `<script type="module" defer>`** · One file per concern keeps modules short; English pages load the same files (`../validation.js`) · INV-03, I18N-02.
- **`validation.js` keeps that exact name** · Project requirement for the deliverable · VAL-*.

## 2. Landing page

- **A talent section between "why Nexova" and "contact"** · The navigation of the briefing includes "Talent" but no section matches it; adding it keeps the six required sections in their order · LND-01, LND-10.
- **Mobile menu with a `<button aria-expanded aria-controls>` and a small script (`nav.js`)**, hidden from `md` · Developer's choice of a hamburger menu; a native button gives keyboard and screen-reader support · LND-04 to LND-06.
- **Progressive enhancement for the menu**: the links are visible in the HTML (HyperText Markup Language); the script collapses them on load · Works without JavaScript · LND-06.
- **Language switcher as a plain link to the twin page (`hreflang`, `lang`)** · No script and crawlable · LND-13, SEO-04.

## 3. Registration form

- **Built in two increments.** First the three fieldsets on one page with full validation; then `form-steps.js` turns them into steps with a review · The first increment already meets the deliverable and makes the second easier to test · FRM-02 to FRM-10.
- **One `<form>`; steps only hide and show its fieldsets (`hidden`)** · Values stay in the page when moving back and forth, with no storage · FRM-06, INV-05.
- **No browser storage (`sessionStorage`, `localStorage`)** · Entered data is personal data; a reload starts an empty form · INV-05.
- **`novalidate` on the form, set by the script** · Custom messages replace the browser's pop-ups only when JavaScript runs; without it, native validation still blocks invalid data · FRM-10, VAL-10.
- **Review step built from `FormData`**, with an "Edit" button per group · A single source of the entered values · FRM-07.
- **Success shown in place**: the form is replaced by the message inside a `role="status"` region, and focus moves to its heading · Simpler than a modal dialog and announced to screen readers · FRM-08.
- **Errors announced through `aria-describedby` and focus on the first invalid field**, not `role="alert"` on every message · Field errors are tied to their control; one alert per field would interrupt the reader repeatedly · VAL-10, A11Y-01. **To be confirmed** with a screen-reader test (task T-29).

## 4. Validation rules

| Rule | Implementation |
| --- | --- |
| VAL-01 | `value.trim().split(/\s+/).length >= 2` |
| VAL-02 | `/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/` |
| VAL-03 | `/^\+\d{1,3}(?:[\s-]?\d){6,14}$/` |
| VAL-05 | `Number.isInteger(n) && n >= 0 && n <= 50`; whole numbers only |
| VAL-07 | Empty, or `new URL(value)` succeeds with protocol `http:` or `https:` |
| VAL-08 | No `maxlength`, so the rule and its message can apply; the counter shows `500 − length`. **To be confirmed**: above 500 the counter and the message show a negative remaining value that states the excess |

- **Timing with three events per field**: `blur` validates format only if the field was typed in (a `dirty` set per form), `change` validates selects, radios and the checkbox, and `input` re-validates only fields that already show an error, plus the comments counter on every keystroke · "Late to warn, early to reward": no errors while typing or tabbing through, immediate relief once fixed; the comments limit is numeric and visible, so it warns at once · VAL-12 to VAL-16, VAL-08.
- **One validation function per rule, reused by every event, "Next" and the confirmation** · A single source of each rule, so the timing never changes the result · VAL-01 to VAL-09, VAL-16.
- **Messages in one dictionary `{ es: {...}, en: {...} }` selected by `document.documentElement.lang`** · One file for both languages, so the twins cannot diverge · I18N-02.

## 5. Brand and imagery

- **The site uses copies of the brand's master SVG (Scalable Vector Graphics) files in `uis/website/img/`** (the brand guide lives in `docs/brand/`, see techContext.md › 5) · `http-server` only serves `uis/website/` · BRD-01.
- **Colours and fonts as Tailwind theme tokens (`@theme` in `src/input.css`)** · One place for the brand values in code; utilities such as `bg-brand-600` follow them · INV-02, BRD-01.
- **Logo and icons drawn as SVG; one or two free-licence photos (Unsplash or Pexels)** · Vector files are light and sharp; photos add warmth to a people business · PERF-02, BRD-02.
- **Photos converted to WebP at the sizes used, with `width` and `height`** · Reduces weight and layout shifts · PERF-02.
- **"Night aurora" visual direction, dark theme only** ([docs/brand/brand-identity.md](../../../brand/brand-identity.md)): deep navy background, hero aurora, grid, frosted-glass details, Geist with one Instrument Serif italic accent word per headline · Chosen by the developer among six previewed directions proposed with the design-intelligence skill; every text and control colour was checked for contrast, which replaced the error red and the control border colour · BRD-01, A11Y-03.
- **Effects in CSS only** (gradients, masks, `backdrop-filter`, `transform` animations defined as Tailwind theme keyframes), no animation library · Keeps the page light and within INV-02 · PERF-01, A11Y-07.
- **Fonts self-hosted in `uis/website/fonts/` as WOFF2 (Web Open Font Format 2) files, Latin subset, `font-display: swap`; only Geist regular is preloaded** · No third-party request or cookies, and no invisible text while fonts load · PERF-01.

## 6. Verification

- Each acceptance criterion is checked by hand in the browser (keyboard, DevTools device mode at 375, 768 and 1280px) and cited by ID in the commit that implements it.
- Interface review with the `web-design-guidelines` skill and accessibility review with the `better-accessibility` skill at the end of each phase.
- Lighthouse and PageSpeed Insights for PERF-01, the W3C (World Wide Web Consortium) validator for the HTML and the Schema.org validator for SEO-03.
