from eval.eval_rag import es_acierto
from scripts.verificar_fuga import buscar_fugas, jaccard

R = [{"doc_id": "a", "ubicacion": "Apply least-privilege"}, {"doc_id": "b", "ubicacion": "p. 3"}]


def test_hit_por_documento():
    assert es_acierto("b", "", R) == 2
    assert es_acierto("z", "", R) is None


def test_hit_con_ubicacion():
    assert es_acierto("a", "least-privilege", R) == 1
    assert es_acierto("a", "otra seccion", R) is None


def test_fuga_exacta_y_reformulada():
    tr = ["¿Qué es el principio de menor privilegio?", "¿Qué es IAM?"]
    ev = [("eval", "que es el principio de menor privilegio"), ("eval", "¿Qué es la separación de funciones?")]
    f = buscar_fugas(tr, ev, None)
    assert len(f) == 1 and f[0][3] == "idéntica"
    ev2 = [("eval", "Explica el principio de menor privilegio")]
    assert buscar_fugas(tr, ev2, None)[0][3] == "palabras similares"


def test_fuga_por_embeddings_simulados():
    emb = lambda ts: [[1.0, 0.0] if "privilegio" in t else [0.0, 1.0] for t in ts]
    f = buscar_fugas(["limitar permisos al mínimo privilegio"], [("e", "dar solo lo necesario, privilegio")], 0.9, emb)
    assert f and f[0][3] == "significado similar"
    assert buscar_fugas(["a b c"], [("e", "x y z")], 0.9, lambda ts: [[1.0, 0.0] if t == "a b c" else [0.0, 1.0] for t in ts]) == []


def test_jaccard():
    assert jaccard("hola mundo", "hola mundo") == 1.0
    assert jaccard("a", "b") == 0.0
