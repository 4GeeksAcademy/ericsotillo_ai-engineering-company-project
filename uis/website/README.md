# `uis/website`

Nexova's public website: a landing page and a talent registration form, in Spanish (base language) and English. Requirements: [docs/content/web/nexova-BRIEFING.en.md](../../docs/content/web/nexova-BRIEFING.en.md). Specification, plan and tasks: [docs/content/web/plans/](../../docs/content/web/plans/spec.md); read them before changing this folder.

## Stack

- Static pages with Tailwind CSS v4 utility classes and plain JavaScript; no framework.
- Tailwind is compiled with its command-line tool: [src/input.css](src/input.css) → [css/styles.css](css/styles.css) (minified, versioned, never edited by hand).
- Pages are linked to `css/styles.css`. Spanish pages live in this folder; their English twins in `en/` are generated from them (see English pages below), so they keep the same structure.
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

## English pages

Never edit `en/*.html` by hand. After changing a Spanish page, add or update its English copy in the replacement table of [scripts/make_en.py](scripts/make_en.py), then run from the repository root:

```bash
uv run --no-project python -I uis/website/scripts/make_en.py
uv run --no-project python -I uis/website/scripts/check_twins.py
```

The first stops if a Spanish text it translates has changed; the second checks that each pair keeps the same tags, `id` attributes (except the four navigation anchors), field names and option values.

> _Spanish version: [README.es.md](./README.es.md)._
