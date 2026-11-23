from eval.eval_rag import es_acierto
from src.rag.loaders import _texto_visible_con_encabezados, cargar_html


def test_varios_doc_id_validos():
    R = [{"doc_id": "x", "ubicacion": "a"}, {"doc_id": "b", "ubicacion": "p"}]
    assert es_acierto("a|b", "", R) == 2
    assert es_acierto("a|c", "", R) is None


def test_respaldo_conserva_encabezados_y_tablas():
    html = "<html><body><nav>menu menu</nav><h2>Inherited Controls</h2><p>Physical controls.</p><table><tr><td>A</td><td>B</td></tr></table><script>x()</script></body></html>"
    t = _texto_visible_con_encabezados(html)
    assert "# Inherited Controls" in t and "Physical controls." in t and "menu" not in t and "x()" not in t


def test_cargar_html_usa_respaldo_si_pierde_contenido(tmp_path, monkeypatch):
    import trafilatura
    monkeypatch.setattr(trafilatura, "extract", lambda *a, **k: "corto")
    f = tmp_path / "d.html"
    f.write_text("<html><body><h2>Seccion uno</h2>" + "<p>" + "palabra " * 200 + "</p></body></html>", encoding="utf-8")
    bloques = cargar_html(f)
    assert bloques[0][0] == "Seccion uno" and len(bloques[0][1]) > 500
