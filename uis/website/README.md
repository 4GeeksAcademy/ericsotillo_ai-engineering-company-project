# `uis/website`

Nexova's public website: a landing page and a talent registration form, in Spanish (base language) and English. Requirements: [docs/content/web/nexova-BRIEFING.en.md](../../docs/content/web/nexova-BRIEFING.en.md). Specification, plan and tasks: [docs/content/web/plans/](../../docs/content/web/plans/spec.md); read them before changing this folder.

## Stack

- Static pages with Tailwind CSS v4 utility classes and plain JavaScript; no framework.
- Tailwind is compiled with its command-line tool: [src/input.css](src/input.css) → [css/styles.css](css/styles.css) (minified, versioned, never edited by hand).
- Pages are linked to `css/styles.css`. Spanish pages live in this folder; their English twins live in `en/` with the same structure and `id` attributes.
- Colours come from role tokens (`bg-surface`, `text-fg`, `text-accent`…) that follow the dark (default) and light themes; see [docs/brand/brand-identity.md](../../docs/brand/brand-identity.md).
- Fonts are self-hosted in [fonts/](fonts/) with their licences.

## Commands

Run from this folder (`pnpm install` once):

| Command | What it does |
| --- | --- |
| `pnpm dev` | Rebuilds `css/styles.css` on every change while you work |
| `pnpm build` | Minified build; run it before committing any change to classes |

Run from the repository root to serve the site on port 3000 (forwarded in Codespaces; set the port to Public for external audits):

```bash
npx http-server uis/website -p 3000 -a 0.0.0.0
```

While developing, add `-c-1` to disable the server's one-hour cache; otherwise the browser may keep an old `css/styles.css`. Keep the default cache for performance audits.

> _Spanish version: [README.es.md](./README.es.md)._
