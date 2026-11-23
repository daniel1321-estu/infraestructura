"""Carga documentos y los convierte en bloques (ubicacion, texto).

ubicacion = "p. 3" (PDF) o la sección/encabezado (HTML/MD/TXT).
Es lo que se cita luego en la respuesta.
"""
import re
from pathlib import Path


def cargar_pdf(ruta: Path) -> list[tuple[str, str]]:
    import fitz  # pymupdf

    bloques = []
    with fitz.open(ruta) as doc:
        for i, pagina in enumerate(doc, start=1):
            texto = pagina.get_text().strip()
            if texto:
                bloques.append((f"p. {i}", texto))
    return bloques


def dividir_por_encabezados(markdown: str, ubicacion_inicial: str = "Introducción") -> list[tuple[str, str]]:
    """Parte un texto en bloques usando líneas que empiezan con '#'."""
    bloques, actual, titulo = [], [], ubicacion_inicial
    for linea in markdown.splitlines():
        m = re.match(r"^#{1,6}\s+(.*\S)\s*$", linea)
        if m:
            if "".join(actual).strip():
                bloques.append((titulo, "\n".join(actual).strip()))
            titulo, actual = m.group(1).strip(), []
        else:
            actual.append(linea)
    if "".join(actual).strip():
        bloques.append((titulo, "\n".join(actual).strip()))
    return bloques


def _texto_visible_con_encabezados(html: str) -> str:
    """Respaldo cuando trafilatura descarta demasiado: texto visible, con los encabezados como '#'."""
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style", "noscript", "nav", "footer", "header", "aside", "form"]):
        t.decompose()
    for h in soup.find_all(["h1", "h2", "h3", "h4"]):
        h.replace_with(f"\n\n# {h.get_text(' ', strip=True)}\n\n")
    texto = soup.get_text("\n")
    texto = re.sub(r"[ \t]+", " ", texto)
    return re.sub(r"\n\s*\n+", "\n\n", texto).strip()


def cargar_html(ruta: Path) -> list[tuple[str, str]]:
    import trafilatura

    html = ruta.read_text(encoding="utf-8", errors="ignore")
    md = trafilatura.extract(html, output_format="markdown", include_tables=True, include_formatting=False) or ""
    visible = _texto_visible_con_encabezados(html)
    # Si la extracción conserva menos del 60 % del texto visible, se usa el respaldo.
    if len(md) < 0.6 * len(visible):
        print(f"[AVISO] {ruta.name}: la extracción conservó solo {len(md)} de {len(visible)} caracteres; uso el respaldo.")
        md = visible
    if not md:
        raise ValueError(f"No se pudo extraer texto de {ruta.name}")
    return dividir_por_encabezados(md)


def cargar_texto(ruta: Path) -> list[tuple[str, str]]:
    return dividir_por_encabezados(ruta.read_text(encoding="utf-8", errors="ignore"))


def cargar(ruta: Path) -> list[tuple[str, str]]:
    ext = ruta.suffix.lower()
    if ext == ".pdf":
        return cargar_pdf(ruta)
    if ext in (".html", ".htm"):
        return cargar_html(ruta)
    if ext in (".md", ".txt"):
        return cargar_texto(ruta)
    raise ValueError(f"Formato no soportado: {ruta.name}")
