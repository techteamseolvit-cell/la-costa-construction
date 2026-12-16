#!/usr/bin/env python3
"""Genera elementor/elementor-embed.html (para pegar en un widget HTML de Elementor)
y elementor/la-costa-imagenes.zip (fotos para subir a Medios) a partir de index.html.

Uso:  python3 tools/build_elementor.py
"""
import re, zipfile, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://techteamseolvit-cell.github.io/la-costa-construction/assets/"

src = (ROOT / "index.html").read_text(encoding="utf-8")

fonts = re.search(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?rel="stylesheet">', src, re.S).group(0)
style = re.search(r"<style>.*?</style>", src, re.S).group(0)
chat = re.search(r'<script src="https://widgets.leadconnectorhq.com/loader.js"[^>]*></script>', src).group(0)
ldjson = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S).group(0)
body = re.search(r"<body>(.*)</body>", src, re.S).group(1).strip()

# Header sticky: respeta la barra de admin de WordPress
style = style.replace("position: sticky; top: 0;", "position: sticky; top: var(--lc-sticky-top, 0px);", 1)

extra_js = """
  // Elementor/WordPress: oculta bloques sueltos que los embeds de terceros agregan debajo del footer
  var IGNORED = ["SCRIPT", "STYLE", "LINK", "NOSCRIPT", "TEMPLATE"];
  var hideStray = function () {
    var footer = document.querySelector(".footer");
    if (!footer) return;
    for (var el = footer.nextElementSibling; el; el = el.nextElementSibling) {
      if (IGNORED.indexOf(el.tagName) > -1) continue;
      var pos = getComputedStyle(el).position;
      if (pos === "static" || pos === "relative") el.style.setProperty("display", "none", "important");
    }
  };
  hideStray();
  new MutationObserver(hideStray).observe(document.body, { childList: true });

  // Header sticky: queda debajo de la barra de admin de WordPress cuando está visible
  var syncStickyTop = function () {
    var bar = document.getElementById("wpadminbar");
    var visible = bar && getComputedStyle(bar).display !== "none" && getComputedStyle(bar).position === "fixed";
    document.documentElement.style.setProperty("--lc-sticky-top", visible ? bar.offsetHeight + "px" : "0px");
  };
  syncStickyTop();
  window.addEventListener("resize", syncStickyTop);
"""
body = body.rstrip()
assert body.endswith("})();\n</script>")
body = body[: -len("})();\n</script>")] + extra_js + "})();\n</script>"

out = "<!-- La Costa Construction Service LLC — pegar en un widget HTML de Elementor (plantilla Elementor Canvas / ancho completo) -->\n"
out += "\n".join([fonts, chat, style, ldjson, body]) + "\n"

# Rutas relativas -> absolutas (GitHub Pages). Para usar Medios de WordPress, cambiar IMG_BASE.
out = out.replace('"assets/', '"' + BASE)
out = re.sub(
    r"  // Carpeta de fotos\..*?\n  // Para el embed[^\n]*\n",
    "  // Carpeta de fotos (debe terminar en /). Por defecto se cargan desde GitHub Pages.\n"
    "  // Para usar Medios de WordPress: subir las fotos y poner aqui la carpeta, ej. https://TUDOMINIO.com/wp-content/uploads/2026/12/\n",
    out,
)
out = out.replace("(assets/img/NOMBRE.webp)", "(NOMBRE.webp)")
rest = [l for l in out.replace(BASE, "").splitlines() if "assets/" in l]
print("lineas con assets/ restantes:", rest)

dest = ROOT / "elementor" / "elementor-embed.html"
dest.write_text(out, encoding="utf-8")

zpath = ROOT / "elementor" / "la-costa-imagenes.zip"
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_STORED) as z:
    for f in sorted((ROOT / "assets" / "img").glob("*.webp")):
        z.write(f, f.name)
print(dest, dest.stat().st_size // 1024, "KB")
print(zpath, zpath.stat().st_size // 1024, "KB")


# ---- Página de gracias ----
ty = (ROOT / "thank-you.html").read_text(encoding="utf-8")
ty_fonts = re.search(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?rel="stylesheet">', ty, re.S).group(0)
ty_style = re.search(r"<style>.*?</style>", ty, re.S).group(0)
ty_body = re.search(r"<body>(.*)</body>", ty, re.S).group(1).strip()
ty_out = "<!-- La Costa Construction — pagina de gracias. Pegar en un widget HTML de Elementor (plantilla Canvas / ancho completo). -->\n"
ty_out += "\n".join([ty_fonts, ty_style, ty_body]) + "\n"
ty_out = ty_out.replace('"assets/', '"' + BASE)
ty_out = ty_out.replace('href="index.html"', 'href="/"')  # boton: lleva a la home del sitio
assert 'assets/' not in ty_out.replace(BASE, "").replace("assets/img/<nombre>", "")
(ROOT / "elementor" / "elementor-thank-you.html").write_text(ty_out, encoding="utf-8")
print("thank-you embed OK")
