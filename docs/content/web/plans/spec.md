# Specification: Nexova public website

The *what*: observable behaviour, contracts and invariants. The *how* is in [plan.md](plan.md) and the order of work in [tasks.md](tasks.md).

- **Source of truth for content**: the iteration briefing, [nexova-BRIEFING.en.md](../nexova-BRIEFING.en.md) (English) and [nexova-BRIEFING.es.md](../nexova-BRIEFING.es.md) (Spanish). This specification references its sections and never copies its text.
- **Requirement IDs** are stable: never renumber them; cite them in commits and verifications.
- **Acceptance criteria** use EARS (Easy Approach to Requirements Syntax): *The site shall…*, *When…*, *While…*, *If…, then…*.

## 1. Scope

In scope:

- A landing page and a talent registration page, in Spanish (base language) and English, served as static files from `uis/website/`.
- Client-side validation and a simulated submission.
- A brand identity (logo, colours, typography, imagery) documented in `docs/brand/`.

Out of scope:

- Sending or storing form data (no server, no browser storage).
- Analytics, cookies and consent banners.
- Languages other than Spanish and English.

## 2. Invariants

- **INV-01** Every visible text that the briefing defines appears literally (headline, subheadline, section texts, contact data, footer, field labels, options, error, success and notice messages).
- **INV-02** All styling comes from Tailwind CSS utility classes compiled into `css/styles.css`; no inline `style` attributes, no `<style>` blocks and no hand-written CSS (CSS: Cascading Style Sheets) beyond Tailwind configuration.
- **INV-03** Each Spanish page and its English twin have the same structure (the same tags in the same order), the same `id` attributes except the four navigation anchors of LND-03, and the same form field `name` and option values.
- **INV-04** The site works from the repository root with `npx http-server uis/website -p 3000 -a 0.0.0.0`, without a build step.
- **INV-05** No personal data entered in the form leaves the page or is written to browser storage. The only stored value is the theme preference (`dark` or `light`).

## 3. Pages

| Page | Spanish | English |
| --- | --- | --- |
| Landing | `index.html` | `en/index.html` |
| Talent registration | `application.html` | `en/application.html` |

## 4. Landing page (LND)

- **LND-01** The landing page shall contain, in this order: header, hero, services, why Nexova, talent, contact and footer. Content: briefing › Landing page content.
- **LND-02** The header shall show the Nexova logo, the navigation (Home, Services, Talent, Contact, in the page language), a language switcher and the theme button (THM-02).
- **LND-03** When a navigation link is activated, the page shall move to its section (`#inicio`/`#home`, `#servicios`/`#services`, `#talento`/`#talent`, `#contacto`/`#contact`).
- **LND-04** While the viewport is narrower than the `md` breakpoint (768px), the navigation shall be collapsed behind a menu button.
- **LND-05** When the menu button is activated, the navigation shall expand and the button shall expose `aria-expanded="true"`; when it is activated again, the Escape key is pressed or a link is chosen, the navigation shall collapse and the button shall expose `aria-expanded="false"`.
- **LND-06** If JavaScript is unavailable, then the navigation links shall remain visible and usable.
- **LND-07** The hero button "Join our talent pool" (briefing › Hero) shall link to the registration page in the same language.
- **LND-08** The services section shall show the three services of the briefing in one column on mobile and three columns from `md`.
- **LND-09** The why Nexova section shall show its four points in one column on mobile and two columns from `md`.
- **LND-10** The talent section shall invite professionals in active or passive job search to register and link to the registration page. Its text derives only from the briefing (sections Your department, Specific restriction).
- **LND-11** The contact section shall show the email as a `mailto:` link and both phone numbers as `tel:` links.
- **LND-12** The footer shall show the copyright line of the briefing and links to the LinkedIn and Instagram profiles listed in the briefing's Schema.org markup.
- **LND-13** When the language switcher is activated, the site shall open the equivalent page in the other language.

## 5. Search engines and discoverability (SEO)

- **SEO-01** Each page shall declare its language in `<html lang>` (`es` or `en`), a `<title>` of 50–60 characters and a meta description of 150–160 characters, aligned with its `<h1>`.
- **SEO-02** Each page shall have exactly one `<h1>` and headings without skipped levels.
- **SEO-03** The landing pages shall embed the briefing's Schema.org `Organization` as JSON-LD (JavaScript Object Notation for Linked Data), with plain URLs (no `<` `>`) and the `description` in the page language.
- **SEO-04** Each page shall link its twin with `<link rel="alternate" hreflang>` for `es`, `en` and `x-default` (Spanish).
- **SEO-05** Each page shall declare a favicon, so the browser logs no 404 error for it.

## 6. Registration form (FRM)

### 6.1 Field contract

Labels, options and messages: briefing › Talent registration form fields. The `name` equals the `id`; option values are the same in both languages (INV-03).

| `id` / `name` | Control | Required | Values | `autocomplete` |
| --- | --- | --- | --- | --- |
| `full-name` | `input type="text"` | yes | | `name` |
| `email` | `input type="email"` | yes | | `email` |
| `phone` | `input type="tel"` | yes | | `tel` |
| `country` | `select` | yes | `ES`, `US`, `other` | `country` |
| `years-experience` | `input type="number"` (`min="0"`, `max="50"`, `step="1"`) | yes | | |
| `sector` | `select` | yes | `technology`, `retail`, `financial-services`, `consulting`, `other` | |
| `english-level` | `select` | yes | `basic`, `intermediate`, `advanced`, `native` | |
| `availability` | `input type="radio"` (4 options) | yes | `immediate`, `1-month`, `2-3-months`, `exploring` | |
| `linkedin` | `input type="url"` | no | | `url` |
| `comments` | `textarea` | no | up to 500 characters | |
| `data-policy` | `input type="checkbox"` | yes | `accepted` | |

### 6.2 Structure and behaviour

- **FRM-01** The registration page shall show, before the form, the notice for companies of briefing › Specific restriction, with the email as a `mailto:` link.
- **FRM-02** The form shall group its fields in three `<fieldset>` elements with a `<legend>`: contact details (`full-name`, `email`, `phone`, `country`), professional background (`years-experience`, `sector`, `english-level`, `availability`, `linkedin`) and final details (`comments`, `data-policy`).
- **FRM-03** Every field shall have a visible `<label>` bound with `for`; required fields shall carry the `required` attribute and a visible marker explained once in the form.
- **FRM-04** Withdrawn (2026-11-30): the form stays on one page with its three groups visible (plan, section 3); the ID is not reused.
- **FRM-05** Withdrawn (2026-11-30): the form stays on one page with its three groups visible (plan, section 3); the ID is not reused.
- **FRM-06** Withdrawn (2026-11-30): the form stays on one page with its three groups visible (plan, section 3); the ID is not reused.
- **FRM-07** Withdrawn (2026-11-30): the form stays on one page with its three groups visible (plan, section 3); the ID is not reused.
- **FRM-08** When the form is submitted and every field is valid, the form shall be replaced by the success message of briefing › Success message, announced to screen readers and with focus on its heading.
- **FRM-09** When "Clear" is activated, the form shall empty every field, remove every error, reset the comments counter and move focus to the first field.
- **FRM-10** If JavaScript is unavailable, then the browser's native validation shall prevent an invalid submission.

## 7. Validation (VAL)

Messages: briefing › Expected error messages, in the page language.

### 7.1 Timing

- **VAL-12** When the user leaves a text, email, phone, number or URL field (blur) with a value that breaks its rule, the site shall show the field's error.
- **VAL-13** When the user leaves an empty required field without having typed in it, the site shall not show an error; required errors appear on submission.
- **VAL-14** When the user changes a select, radio or checkbox, the site shall validate that field.
- **VAL-15** While a field shows an error, the site shall validate it again on every change and remove the error as soon as the value is valid.
- **VAL-16** When the form is submitted, the site shall validate every field, show all their errors and move focus to the first invalid field.

### 7.2 Rules

- **VAL-01** Full name: at least two words after trimming.
- **VAL-02** Email: contains `@` and a domain with at least one dot (for example `name@company.com`); `name@company` is invalid.
- **VAL-03** Phone: starts with `+` and a country code, followed by the number; spaces between digit groups are allowed (`+34 612 345 678`, `+1 305 555 0191`).
- **VAL-04** Country, sector and English level: an option other than the empty placeholder is selected.
- **VAL-05** Years of experience: a whole number from 0 to 50.
- **VAL-06** Availability: one option is selected.
- **VAL-07** LinkedIn: empty, or a valid URL that starts with `http://` or `https://`.
- **VAL-08** Comments: at most 500 characters; a counter of remaining characters is always visible and updates while typing, and the error appears as soon as the text exceeds 500 characters.
- **VAL-09** Data policy: the checkbox is checked.
- **VAL-10** If a field is invalid, then the site shall show its message next to the field, set `aria-invalid="true"` and reference the message with `aria-describedby`; when it becomes valid, it shall remove both.
- **VAL-11** If the form is submitted with any invalid field, then the site shall not show the success message.

## 8. Accessibility (A11Y)

Target: WCAG (Web Content Accessibility Guidelines) 2.2 level AA.

- **A11Y-01** Every interactive element shall be reachable and operable with the keyboard, in a logical order, with a visible focus indicator.
- **A11Y-02** Each page shall start with a "skip to content" link that moves focus to `<main>`.
- **A11Y-03** Text shall reach a contrast of 4.5:1 (3:1 for large text and interface component boundaries).
- **A11Y-04** Information shall never rely on colour alone (errors combine colour, text and an icon).
- **A11Y-05** The pages shall reflow at 320px width without horizontal scrolling and remain usable at 200% zoom.
- **A11Y-06** Images shall have an `alt` text that describes their purpose, or `alt=""` when decorative.
- **A11Y-07** Motion shall only run under `prefers-reduced-motion: no-preference`.

## 9. Languages (I18N)

- **I18N-01** Spanish pages shall use the Spanish briefing and English pages the English briefing as their only source of text.
- **I18N-02** Validation messages shall be shown in the language of the page (`<html lang>`).

## 10. Theme (THM)

Dark is the brand theme; a light theme improves reading in bright light, such as outdoors on a phone.

- **THM-01** On a first visit, the site shall show the dark theme.
- **THM-02** The header of every page shall show a theme button whose accessible name states the theme it switches to, in the page language.
- **THM-03** When the theme button is activated, the site shall switch between the dark and light themes, update the button and remember the choice for later visits.
- **THM-04** When a page loads with a remembered choice, the site shall apply it before the first paint, so the other theme never flashes.
- **THM-05** If JavaScript is unavailable, then the site shall show the dark theme and hide the theme button.
- **THM-06** Both themes shall meet A11Y-03, and each shall use the logo version made for its background.

## 11. Performance (PERF)

- **PERF-01** Each page shall score at least 80 for Performance in PageSpeed Insights (mobile) on the public Codespaces URL; target 90. If PageSpeed Insights cannot reach the pages (for example, behind the Codespaces port warning page), Lighthouse in Chrome DevTools on the same URL, with a screenshot, is the evidence.
- **PERF-02** Raster images shall be WebP with explicit `width` and `height`; images below the first screen shall load lazily.
- **PERF-03** Each page shall load without errors in the browser console.

## 12. Brand (BRD)

- **BRD-01** The logo, colours and typography shall follow the brand guide in [docs/brand/brand-identity.md](../../../brand/brand-identity.md).
- **BRD-02** Every third-party photo shall have a licence that allows commercial use, recorded with its source and author in the brand guide.
