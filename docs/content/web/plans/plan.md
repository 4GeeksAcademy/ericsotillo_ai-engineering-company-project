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
├── theme.js              theme button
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
- **Sticky header with a frosted-glass background; a base layer in `src/input.css` sets one `:focus-visible` outline in `accent` and `scroll-padding-top` for the header height** · One focus style for every control, and anchor targets or focused elements never hide behind the sticky header (WCAG 2.4.11) · A11Y-01, A11Y-02.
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
| VAL-07 | Empty, or `URL.parse(value)` returns a URL with protocol `http:` or `https:`. The briefing's message does not say which format is expected, so a visible hint ("Empieza por https://…") is tied to the field with `aria-describedby`, as for the phone (developer request, 2026-11-30) |
| VAL-08 | `maxlength="500"` in the HTML, so the limit holds without JavaScript (FRM-10); the script removes it, like `novalidate`, so the rule and its message can apply. The counter shows `length/500` and, above the limit, the excess ("520/500 caracteres · sobran 20"); the briefing's message keeps its literal "(quedan X)" with X never below 0. Without JavaScript the counter reads "Máximo 500 caracteres" (developer request, 2026-11-30) |

- **Timing with three events per field**: `blur` validates format only if the field was typed in (a `dirty` set per form), `change` validates selects, radios and the checkbox, and `input` re-validates only fields that already show an error, plus the comments counter on every keystroke · "Late to warn, early to reward": no errors while typing or tabbing through, immediate relief once fixed; the comments limit is numeric and visible, so it warns at once · VAL-12 to VAL-16, VAL-08.
- **One validation function per rule, reused by every event, "Next" and the confirmation** · A single source of each rule, so the timing never changes the result · VAL-01 to VAL-09, VAL-16.
- **Messages in one dictionary `{ es: {...}, en: {...} }` selected by `document.documentElement.lang`** · One file for both languages, so the twins cannot diverge · I18N-02.

## 5. Brand and imagery

- **The site uses copies of the brand's master SVG (Scalable Vector Graphics) files in `uis/website/img/`** (the brand guide lives in `docs/brand/`, see techContext.md › 5) · `http-server` only serves `uis/website/` · BRD-01.
- **Colours and fonts as Tailwind theme tokens (`@theme` in `src/input.css`)** · One place for the brand values in code; utilities such as `bg-brand-600` follow them · INV-02, BRD-01.
- **Logo and icons drawn as SVG; one or two free-licence photos (Unsplash or Pexels)** · Vector files are light and sharp; photos add warmth to a people business · PERF-02, BRD-02.
- **Photos converted to WebP at the sizes used, with `width` and `height`** · Reduces weight and layout shifts · PERF-02.
- **"Night aurora" visual direction, dark theme by default** (light theme in section 6) ([docs/brand/brand-identity.md](../../../brand/brand-identity.md)): deep navy background, hero aurora, grid, frosted-glass details, Geist with one Instrument Serif italic accent word per headline · Chosen by the developer among six previewed directions proposed with the design-intelligence skill; every text and control colour was checked for contrast, which replaced the error red and the control border colour · BRD-01, A11Y-03.
- **Effects in CSS (Cascading Style Sheets) only** (gradients, masks, `backdrop-filter`, `transform` animations defined as Tailwind theme keyframes), no animation library · Keeps the page light and within INV-02 · PERF-01, A11Y-07.
- **Fonts self-hosted in `uis/website/fonts/` as WOFF2 (Web Open Font Format 2) files, Latin subset, `font-display: swap`; only Geist regular is preloaded** · No third-party request or cookies, and no invisible text while fonts load · PERF-01.

## 6. Theme

- **Dark on first visit; the light theme only on request** · Developer's choice: the dark aurora is the brand's identity · THM-01.
- **Semantic colour tokens backed by CSS variables**: Tailwind tokens (`bg-surface`, `text-fg`, `text-accent`…) read variables whose dark values live on `:root` and light values on `[data-theme="light"]`, in `src/input.css`. Components never repeat classes per theme · One markup for both themes; switching only swaps variables · THM-03, THM-06, INV-02.
- **A `light:` custom variant only for exceptions**, such as swapping the dark and light logo files · THM-06.
- **A few lines of inline script in `<head>`** read the stored preference and set `data-theme` before the page paints; `theme.js` wires the button and stores the choice in `localStorage` · Prevents a flash of the wrong theme; a theme preference is not personal data · THM-03, THM-04, INV-05.
- **The button is rendered hidden and revealed by the script** · Without JavaScript the dark theme stays and no dead button is shown · THM-05.
- **The light theme gets its own verified palette** in the brand guide (darker accents, error red `#B91C1C`, white text on a `#0F766E` → `#1D4ED8` button) · The dark-theme accents fail contrast on white · THM-06, A11Y-03.

## 7. Verification

- Each acceptance criterion is checked by hand in the browser (keyboard, DevTools device mode at 375, 768 and 1280px) and cited by ID in the commit that implements it.
- Interface review with the `web-design-guidelines` skill and accessibility review with the `better-accessibility` skill at the end of each phase.
- Lighthouse and PageSpeed Insights for PERF-01, the W3C (World Wide Web Consortium) validator for the HTML and the Schema.org validator for SEO-03.
