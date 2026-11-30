# `docs/content` folder

This folder holds, per iteration topic, the **iteration briefing** (the project requirements that stakeholders hand over, kept exactly as received) and the **iteration plans** derived from it.

- **Main purpose**: keep the original requirements of every iteration, and the specification that implements them, next to the code, so each decision can be traced back to its source.
- **Structure**: one subfolder per iteration topic (for example, `web/` for the public website):
  - the briefing in English (`*.en.md`) and its Spanish translation (`*.es.md`);
  - `plans/`, following spec-driven development: `spec.md` (what the system does, with acceptance criteria), `plan.md` (how, with decisions and reasons) and `tasks.md` (ordered, atomic tasks);
  - `tests/`, the evidence that the result meets the plan: validator, Lighthouse and PageSpeed results with the decision on each finding.
- **Rules**:
  - Treat briefings as read-only sources of truth.
  - Plans are living documents: change them in the same commit as the code they affect, and read them before working on their iteration.
  - Record cross-cutting decisions in [techContext.md](../../memory-bank/techContext.md) and progress in [progress.md](../../memory-bank/progress.md).

> _Spanish version: [README.es.md](./README.es.md)._
