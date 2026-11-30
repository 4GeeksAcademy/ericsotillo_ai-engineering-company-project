# Nexova brand identity

Visual identity for every Nexova application. The public website is the first one to apply it ([uis/website](../../uis/website/README.md)); other applications copy the master files they need from this folder.

**Direction: "Night aurora".** A dark, luminous interface: a slow aurora of teal, blue and a warm amber spark over a deep navy background, a faint grid, frosted-glass details and one serif word in italics per headline. It signals a modern, precise firm that still puts people first. A light theme with the same roles and a softer aurora is available on request (section 3).

## 1. Voice

- The copy defined in the iteration briefings is used literally; never rewrite it to fit a layout.
- Professional, direct and warm. Short sentences, concrete figures ("+500 successful selection processes").
- Spanish addresses the reader as *tú* (as the briefing does: "Únete", "Ingresa"); English uses *you*.
- No hype words ("revolutionary", "best-in-class") and no emoji.

## 2. Logo

**Idea**: an "N" whose right stem is a person, with a golden head. The company and the professional live in the same letter, as in Nexova's work: connecting companies with talent. Its diagonal carries the aurora gradient of the brand.

### 2.1 Pieces

Master files in SVG (Scalable Vector Graphics), in [logo/](logo/). The wordmark is outlined (Geist SemiBold, tracking −3.5%), so it never depends on an installed font.

| File | Piece | Use |
| --- | --- | --- |
| [nexova-logo-dark.svg](logo/nexova-logo-dark.svg) | Symbol + wordmark | Default: website header and dark surfaces |
| [nexova-logo-light.svg](logo/nexova-logo-light.svg) | Symbol + wordmark | White or light backgrounds: documents, presentations |
| [nexova-symbol-dark.svg](logo/nexova-symbol-dark.svg) | Symbol | Large brand moments on dark backgrounds |
| [nexova-symbol-light.svg](logo/nexova-symbol-light.svg) | Symbol | Large brand moments on light backgrounds |
| [nexova-icon.svg](logo/nexova-icon.svg) | Symbol inside the aurora tile | Favicon, app icon, social media avatar |

The light versions use darker gradient stops (`#0D9488` → `#2563EB` → `#D97706`), because the dark-theme stops disappear on white.

### 2.2 Rules

- **Clear space**: at least one quarter of the symbol's height on every side.
- **Minimum size**: the horizontal logo 28px high; the symbol 24px. Below 24px, and always for favicons, use the icon (checked at 16px).
- **Background**: dark versions on the dark theme (or dark photos with an overlay); light versions on the light theme, white or light surfaces; the icon on any background.
- **Never**: change or reorder the gradient colours, use a dark version on a light background, stretch or rotate the logo, add outlines, shadows or glows, retype the wordmark with live text, or place it on a busy image without an overlay.

## 3. Colour

Two themes with the same roles: **dark** (the brand theme, shown by default) and **light** (on request, for bright light such as a phone outdoors). Text and controls always sit on a solid surface; aurora colours are decoration and never carry text.

### 3.1 Tokens

Tokens are named by role, so a component keeps its classes and only the values change with the theme.

| Token | Dark | Light | Role |
| --- | --- | --- | --- |
| `bg` | `#070B16` | `#F8FAFC` | Page background |
| `surface` | `#0B1222` | `#FFFFFF` | Header, inputs, form panels |
| `elevated` | `#111A2E` | `#F1F5F9` | Elevated cards |
| `line` | `#1E293B` | `#E2E8F0` | Decorative dividers and card outlines (not for controls) |
| `control` | `#64748B` | `#64748B` | Borders of inputs, selects, radios and checkboxes |
| `fg` | `#F1F5F9` | `#0F172A` | Main text |
| `fg-soft` | `#CBD5E1` | `#334155` | Lead paragraphs |
| `fg-muted` | `#94A3B8` | `#475569` | Secondary text, helper text, placeholders |
| `accent` | `#5EEAD4` | `#0F766E` | Links, focus ring, highlights, primary button start |
| `accent-2` | `#93C5FD` | `#1D4ED8` | Primary button end, gradient text |
| `gold` | `#FCD34D` | `#B45309` | Gradient text end, small highlights |
| `danger` | `#F87171` | `#B91C1C` | Errors (text, icon, border) |
| `success` | `#34D399` | `#047857` | Success states |
| `on-accent` | `#04121A` | `#FFFFFF` | Text on the primary button |

Aurora (decorative only): teal `#14B8A6`, blue `#3B82F6`, amber `#F59E0B`, at 20–45% opacity on dark and 14–22% on light. Avoid purple and pink gradients: they read as generic "AI" styling.

### 3.2 Verified contrast

WCAG (Web Content Accessibility Guidelines) 2.2 AA needs 4.5:1 for text and 3:1 for large text and control boundaries. Ratios computed with the WCAG relative-luminance formula, on `bg` / `surface` / `elevated`:

| Token | Dark | Light |
| --- | --- | --- |
| `fg` | 17.94 / 17.06 / 15.83 | 17.06 / 17.85 / 16.30 |
| `fg-soft` | 13.24 / 12.59 / 11.68 | 9.90 / 10.35 / 9.45 |
| `fg-muted` | 7.67 / 7.29 / 6.76 | 7.24 / 7.58 / 6.92 |
| `accent` | 13.29 / 12.63 / 11.72 | 5.23 / 5.47 / 5.00 |
| `accent-2` | 10.90 / 10.36 / 9.62 | 6.41 / 6.70 / 6.12 |
| `gold` | 13.63 / 12.96 / 12.03 | 4.80 / 5.02 / 4.58 |
| `danger` | 7.11 / 6.76 / 6.27 | 6.18 / 6.47 / 5.91 |
| `success` | 10.22 / 9.72 / 9.02 | 5.24 / 5.48 / 5.01 |
| `control` (boundary, needs 3:1) | 4.13 / 3.93 / 3.64 | 4.55 / 4.76 / 4.34 |

- `on-accent` on the primary button: dark 12.83 (`accent`) and 10.52 (`accent-2`); light 5.47 (`accent`) and 6.70 (`accent-2`).
- Rejected in dark: `#DC2626` for errors (3.87 on `surface`) and `#475569` for control borders (2.47 on `surface`).
- Rejected in light: `#DC2626` for errors (4.41 on `elevated`) and white text on the logo's teal `#0D9488` (3.74).

## 4. Typography

| Family | Use | Weights | Licence |
| --- | --- | --- | --- |
| Geist | Everything: headings, body, interface | 400, 500, 600, 700 | SIL Open Font License |
| Instrument Serif *Italic* | One or two accent words per headline, never body text | 400 italic | SIL Open Font License |

- Fonts are self-hosted as WOFF2 (Web Open Font Format 2) files with `font-display: swap`; no third-party font service.
- Headings: tight tracking (`-0.03em` to `-0.04em`), weight 600; the hero headline scales from 36px on mobile to 64px on desktop.
- Body: 16–17px, line height 1.6, at most about 70 characters per line.
- The accent word may use the gradient text (`accent` → `accent-2` → `gold`).

## 5. Effects

Each effect has a job; none is used just to decorate.

| Effect | Where | Rule |
| --- | --- | --- |
| Aurora | Hero background only, one per page | Layered radial gradients; slow drift (about 18s) using `transform` only |
| Grid | Behind the hero | 1px lines at 12% opacity, faded out with a radial mask |
| Frosted glass | Small elements only: badge, sticky header | `backdrop-filter` blur; never behind long text |
| Gradient text | The accent word of a headline and large figures | Never on body text or links |
| Spotlight | Cards on hover and keyboard focus | Soft `accent` radial glow; the card must also be readable without it |
| Glow | Primary button | Soft `accent` shadow (dark theme only) |

## 6. Shapes and components

- Radius: 12px buttons and inputs, 18px cards, full for pills and badges.
- Primary button: `accent` → `accent-2` gradient with `on-accent` text. Secondary button: transparent with a `line` outline. Only one primary action per view.
- Inputs: `surface` background, `control` border, `fg` text, `fg-muted` placeholder; focus shows a 2px `accent` ring.
- Theme button in the header: a sun icon in the dark theme and a moon icon in the light theme; its accessible name states the theme it switches to.
- Errors combine three cues: `danger` border, an icon and the message text.

## 7. Iconography

Outline icons on a 24px grid, 1.75 stroke, rounded caps and joins, drawn in SVG, in `accent` or `fg-soft`. One style across all applications; no emoji. Icons use `currentColor`, so each application colours them with its own styles; decorative icons carry `aria-hidden="true"`.

| File | Meaning |
| --- | --- |
| [service-headhunting.svg](icons/service-headhunting.svg) | Executive headhunting: a magnifying glass with a person inside |
| [service-support.svg](icons/service-support.svg) | Customer support outsourcing: a headset with a microphone |
| [service-training.svg](icons/service-training.svg) | Corporate training: a presentation board with a rising line |
| [contact-email.svg](icons/contact-email.svg) | Contact by email: an envelope |
| [contact-phone.svg](icons/contact-phone.svg) | Contact by phone: a handset |
| [sector-technology.svg](icons/sector-technology.svg) | Technology sector: a processor chip |
| [sector-retail.svg](icons/sector-retail.svg) | Retail sector: a shopping bag |
| [sector-finance.svg](icons/sector-finance.svg) | Financial services sector: a rising bar chart |
| [flag-es.svg](icons/flag-es.svg) | Spain (Valencia office): simplified flag, no coat of arms |
| [flag-us.svg](icons/flag-us.svg) | United States (Miami office): simplified flag, no stars |
| [social-linkedin.svg](icons/social-linkedin.svg) | LinkedIn profile link: "in" inside a rounded square, in the brand outline style (not the official logo) |
| [social-instagram.svg](icons/social-instagram.svg) | Instagram profile link: camera outline, in the brand outline style (not the official logo) |

Flags are the only filled icons: they keep their real colours, with a thin outline so they stand out on both themes. They are drawn in SVG because Windows has no flag emoji (it shows the letters "ES" and "US").

The favicon is the logo icon, [nexova-icon.svg](logo/nexova-icon.svg).

## 8. Imagery

- Photos show real professionals at work, natural light, diverse teams; no generic handshakes or stock clichés.
- Photos are toned to sit on the dark theme (dark overlay or desaturated background) and exported as WebP at the size used.
- Every third-party photo is recorded below with its source, author and licence, which must allow commercial use.

| File | Source | Author | Licence |
| --- | --- | --- | --- |
| [talent-team-640.webp](photos/talent-team-640.webp), [-1280](photos/talent-team-1280.webp): diverse team of several ages talking in a bright city office | [Unsplash](https://unsplash.com/photos/diverse-group-of-people-in-a-modern-office-meeting-YyJNda7nsPo) | Vitaly Gariev | [Unsplash License](https://unsplash.com/license) (free, not Unsplash+) |
| [services-consulting-640.webp](photos/services-consulting-640.webp), [-1280](photos/services-consulting-1280.webp): consultant reviewing documents with a team | [Pexels](https://www.pexels.com/photo/group-of-business-people-working-together-7691694/) | Yan Krukau | [Pexels License](https://www.pexels.com/license/) |

Both licences allow commercial use without attribution; licences checked on 2026-11-30. Each photo is exported at 640 and 1280px wide, without metadata.

## 9. Motion

- Interface transitions: 150–300ms, ease-out on enter.
- Ambient motion (aurora): slow and continuous, never behind text that is being read.
- Every animation stops when the system asks for reduced motion (`prefers-reduced-motion: reduce`).
