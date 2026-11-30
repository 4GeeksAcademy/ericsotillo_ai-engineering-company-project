# `uis/website`

Sitio web público de Nexova: una landing page y un formulario de registro de talento, en español (idioma base) e inglés. Requisitos: [docs/content/web/nexova-BRIEFING.es.md](../../docs/content/web/nexova-BRIEFING.es.md). Especificación, plan y tareas: [docs/content/web/plans/](../../docs/content/web/plans/spec.md); léelos antes de cambiar esta carpeta.

## Stack

- Páginas estáticas con clases utilitarias de Tailwind CSS v4 y JavaScript sin framework.
- Tailwind se compila con su herramienta de línea de comandos: [src/input.css](src/input.css) → [css/styles.css](css/styles.css) (minificado, versionado y nunca editado a mano).
- Las páginas enlazan `css/styles.css`. Las páginas en español viven en esta carpeta; sus gemelas en inglés, en `en/`, se generan a partir de ellas (ver Páginas en inglés más abajo), así que mantienen la misma estructura.
- Los colores salen de tokens por función (`bg-surface`, `text-fg`, `text-accent`…) que siguen el tema oscuro (por defecto) y el claro; ver [docs/brand/brand-identity.md](../../docs/brand/brand-identity.md).
- Las fuentes se sirven desde [fonts/](fonts/), con sus licencias.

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

Mientras desarrollas, añade `-c-1` para desactivar la caché de una hora del servidor; si no, el navegador puede seguir usando un `css/styles.css` antiguo. Mantén la caché por defecto para las auditorías de rendimiento.

## Páginas en inglés

No edites `en/*.html` a mano. Después de cambiar una página en español, añade o actualiza su texto en inglés en la tabla de sustituciones de [scripts/make_en.py](scripts/make_en.py) y ejecuta desde la raíz del repositorio:

```bash
uv run --no-project python -I uis/website/scripts/make_en.py
uv run --no-project python -I uis/website/scripts/check_twins.py
```

El primero se detiene si cambió un texto en español que traduce; el segundo comprueba que cada pareja mantiene las mismas etiquetas, atributos `id` (salvo las cuatro anclas del menú), nombres de campo y valores de opción.
