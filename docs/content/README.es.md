# Carpeta `docs/content`

Esta carpeta contiene, por tema de iteración, el **briefing de la iteración** (los requisitos del proyecto que entregan los stakeholders, guardados tal como se recibieron) y los **planes de la iteración** que se derivan de él.

- **Propósito principal**: conservar los requisitos originales de cada iteración, y la especificación que los implementa, junto al código, para poder rastrear cada decisión hasta su origen.
- **Estructura**: una subcarpeta por tema de iteración (por ejemplo, `web/` para el sitio web público):
  - el briefing en inglés (`*.en.md`) y su traducción al español (`*.es.md`);
  - `plans/`, según el desarrollo guiado por especificaciones: `spec.md` (qué hace el sistema, con criterios de aceptación), `plan.md` (cómo, con decisiones y motivos) y `tasks.md` (tareas atómicas y ordenadas);
  - `tests/`, la evidencia de que el resultado cumple el plan: resultados de validadores, Lighthouse y PageSpeed, con la decisión tomada sobre cada hallazgo.
- **Reglas**:
  - Trata los briefings como fuentes de verdad de solo lectura.
  - Los planes son documentos vivos: cámbialos en el mismo commit que el código al que afectan, y léelos antes de trabajar en su iteración.
  - Registra las decisiones transversales en [techContext.md](../../memory-bank/techContext.md) y el avance en [progress.md](../../memory-bank/progress.md).
