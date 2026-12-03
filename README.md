# La Costa Construction Service LLC — Landing

- `index.html`: landing completa (misma estructura que el ejemplo PDD, con la marca de La Costa).
- `assets/logos/`: logos del brandbook (SVG).
- `assets/img/`: fotos `.webp` (nombres en `PROMPTS_IMAGENES.md`). Si falta una, se muestra un fondo navy con la marca.
- `PROMPTS_IMAGENES.md`: 12 prompts para generar las fotos de proyecto.

## Antes de publicar
- `GHL_FORM_ID` (final de `index.html`): pegar el ID del formulario de GoHighLevel. Vacío = formulario de respaldo por email.
- Para embeber en WordPress/Elementor: cambiar `IMG_BASE` y las rutas `assets/...` a la URL absoluta de GitHub Pages
  (`https://techteamseolvit-cell.github.io/la-costa-construction/assets/...`).

## Elementor
- `elementor/elementor-embed.html`: código para pegar en un widget **HTML** de Elementor (plantilla Canvas / ancho completo). Las fotos y logos cargan desde GitHub Pages.
- `elementor/la-costa-imagenes.zip`: las 13 fotos `.webp` para subir a Medios de WordPress.
- Para usar las fotos desde Medios: subirlas y cambiar `IMG_BASE` (en el script del HTML) a la carpeta de uploads, ej. `https://TUDOMINIO.com/wp-content/uploads/2026/12/`.
- Regenerar después de cambiar `index.html`: `python3 tools/build_elementor.py`.

## Página de gracias
- `thank-you.html`: página de gracias (fondo `project-01`, capa navy, logo, H2, texto y botón a la home).
- `elementor/elementor-thank-you.html`: versión para pegar en Elementor (el botón apunta a `/`; cámbialo si tu home es otra URL).
