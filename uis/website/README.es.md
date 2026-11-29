# `uis/website`

Sitio web público de Nexova: una landing page y un formulario de registro de talento, en español (idioma base) e inglés. Requisitos: [docs/content/web/nexova-BRIEFING.es.md](../../docs/content/web/nexova-BRIEFING.es.md). Especificación, plan y tareas: [docs/content/web/plans/](../../docs/content/web/plans/spec.md); léelos antes de cambiar esta carpeta.

## Stack

- Páginas estáticas con clases utilitarias de Tailwind CSS v4 y JavaScript sin framework.
- Tailwind se compila con su herramienta de línea de comandos: [src/input.css](src/input.css) → [css/styles.css](css/styles.css) (minificado, versionado y nunca editado a mano).
- Las páginas enlazan `css/styles.css`. Las páginas en español viven en esta carpeta; sus gemelas en inglés, en `en/`, con la misma estructura y los mismos atributos `id`.

## Comandos

Desde esta carpeta (`pnpm install` una vez):

| Comando | Qué hace |
| --- | --- |
| `pnpm dev` | Regenera `css/styles.css` con cada cambio mientras trabajas |
| `pnpm build` | Compilación minificada; ejecútala antes de hacer commit de cualquier cambio de clases |

Desde la raíz del repositorio, para servir el sitio en el puerto 3000 (reenviado en Codespaces; pon el puerto en Public para auditorías externas):

```bash
npx http-server uis/website -p 3000 -a 0.0.0.0
```
