# Progress: Nexova Solutions

Last updated: 2026-11-30

## Done

**Infrastructure for coding agents (Milestone 1)**: completed.

- Company briefing in [BRIEFING.md](../BRIEFING.md) (renamed from `CONTEXT.md`).
- Memory bank: [projectbrief.md](projectbrief.md) (business), [techContext.md](techContext.md) (technical context) and [progress.md](progress.md) (progress).
- Memory bank translated into English (source of truth); Spanish translation of the brief in [projectbrief.es.md](projectbrief.es.md).
- Agent instructions in [AGENTS.md](../AGENTS.md) (session start, language, pre-commit flow, protected paths, stop and ask); Spanish translation in [AGENTS.es.md](../AGENTS.es.md).
- [.gitignore](../.gitignore) for secrets (`.env`), Python, Node, logs and OS files.
- First agent rule: [docs-style](../.agents/rules/docs-style.md), auto-attached to Markdown files.
- First agent skill: [update-memory-bank](../.agents/skills/update-memory-bank/SKILL.md), indexed in [AGENTS.md](../AGENTS.md) and used in pre-commit step 5.

## In progress

**Public website (Milestone 2)**: started.

- Iteration briefing in [nexova-BRIEFING.en.md](../docs/content/web/nexova-BRIEFING.en.md) (Spanish translation: [nexova-BRIEFING.es.md](../docs/content/web/nexova-BRIEFING.es.md)).
- Scope: landing page and talent registration form with validation, in Spanish and English, in `uis/website/`. Technical decisions in [techContext.md](techContext.md), section 5.
- Specification, plan and tasks approved: [docs/content/web/plans/](../docs/content/web/plans/spec.md). Tooling ready: Tailwind CSS build in `uis/website/`.
- Completed tasks: T-01 (brand identity guide, "night aurora" direction, in [docs/brand/brand-identity.md](../docs/brand/brand-identity.md)); T-02 (logo: symbol, horizontal logo and icon in [docs/brand/logo/](../docs/brand/logo/)); T-03 (service icons in [docs/brand/icons/](../docs/brand/icons/); the logo icon is the favicon); T-04 (two licensed photos in [docs/brand/photos/](../docs/brand/photos/), for the talent and services sections).
- Specification updated with a light/dark theme switch (developer request, approved 2026-11-30); T-37 (light palette and role-based tokens in the brand guide) completed.
- T-05 completed: role colour tokens for both themes, self-hosted fonts with their licences, aurora, grid and gradient-text utilities in `uis/website/src/input.css`. Phase 1 (brand and design system) is complete.
- Phase 2 (Spanish landing page) complete: T-06 to T-14, T-38 (theme button) and T-15 (review at 375, 768 and 1280px, keyboard order and interface guidelines). Merged into `feature/public-website` (PR #6).
- Phase 3 (Spanish registration form) started on `feature/website-form`: T-16 completed (`uis/website/application.html` with header, footer, heading and the notice for companies); T-17 to T-19 completed (the three fieldsets, the "Send" and "Clear" buttons; native validation blocks an invalid submission without JavaScript).
- T-20 completed: error state (danger border, `.field-error` message with icon) and the hidden success panel with the briefing message.
- T-21 completed: `uis/website/validation.js` with the message dictionary (es/en), `showError` / `clearError` and the `input`, `focusout` and `change` wiring.
- T-22 completed: rules for full name, email and phone (20 cases checked, timing checked with real typing).
- T-23 completed: rules for the selects, years of experience and availability.
- T-24 completed: rules for LinkedIn, comments (live counter, negative above 500) and the data policy. Every field now has its rule.
- Developer decision (2026-11-30): the form stays on one page, without steps or a review step; FRM-04 to FRM-07, T-27 and T-28 are withdrawn in the [plan documents](../docs/content/web/plans/plan.md).
- T-25 completed: submission validates every field, focuses the first error with its label visible and shows the success message; the mobile header lost 12px of empty space that hid that label.
- T-26 completed: "Clear" removes every error, resets the counter and the typed-in fields, and focuses the first field.
- T-29 completed: keyboard walk (21 stops, visible focus), accessible names and descriptions, 320px reflow and 200% zoom on both pages, accessibility review skill (no high or medium findings; three low ones fixed) and a Windows Narrator test by the developer, which confirmed the error announcement pattern. Phase 3 (Spanish registration form) is complete, with landing page refinements made during the developer's review.
- Phase 3 merged into `feature/public-website` (PR #7).
- Phase 4 (English version) started on `feature/website-english`: T-30 completed (`uis/website/en/index.html`, built from the Spanish page with the English briefing's copy; only the four navigation anchors change, following LND-03).
- T-31 completed: `uis/website/en/application.html`; `validation.js` shows the English messages from `<html lang="en">` without changes.
- T-32 completed: language switcher (a plain link to the twin page) and `hreflang` links (`es`, `en`, `x-default`) on the four pages; below 640px the header controls shrink so they fit one row at 320px.
- T-33 completed: both pairs have the same tags, ids (except the four LND-03 anchors), field names and option values; INV-03 reworded to say so. Phase 4 (English version) is complete.
- Phase 4 merged into `feature/public-website` (PR #8).
- Phase 5 (audit and delivery) started on `chore/website-audit`: T-34 completed (W3C Nu HTML checker: 0 messages on the four pages; Schema.org validator: one `Organization`, 0 errors and 0 warnings on both landing pages; both validators shown to flag a deliberately broken input).
- T-35 completed: Lighthouse 13.6.0 (local, mobile) scores 99–100 in Performance and 100 in Accessibility, Best practices and SEO on the four pages; no finding required a change. Results and decisions in [docs/content/web/tests/audit-report.md](../docs/content/web/tests/audit-report.md).
- T-36 completed: PageSpeed Insights only reached the Codespaces port warning page, so PERF-01 uses the allowed fallback, Lighthouse 13.5.0 in Chrome DevTools on the public URL (mobile): Performance 97–100, Accessibility and Best practices 100, SEO 63 only because Codespaces sends `X-Robots-Tag: noindex`. Reports and screenshot in [docs/content/web/tests/](../docs/content/web/tests/audit-report.md). Phase 5 (audit and delivery) is complete.
- Next: pull request `chore/website-audit` into `feature/public-website`, then the final pull request into `main` with the public URL and the screenshot.

## Next

- Upcoming iterations planned, according to [README.md](../README.md): Programming, Backend, Telemetry, RAG (Retrieval-Augmented Generation), Agents, Workflows and Real time. The scope of each one will be defined when it starts.

## Problems / blockers

| Problem | Impact | When it gets resolved (planned) |
| --- | --- | --- |
| `uv sync` fails in `post-create.sh`: there is no `pyproject.toml` | The devcontainer creation script stops at that step | When the first Python project (backend) is created |
| `@repo/shared-types`: `main` and `types` point to `index.ts`, but the file is at `types/index.ts` | Importing the package will fail | When the first app uses the package |

Briefing inconsistencies to be confirmed: see [projectbrief.md](projectbrief.md), section 6.
