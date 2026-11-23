import pytest

import src.agent.analizador as analizador
import src.agent.decidir as decidir
from src.agent.analizador import extraer_json, validar_analisis
from src.config import load_settings


@pytest.fixture(autouse=True)
def entorno(tmp_path, monkeypatch):
    monkeypatch.setenv("TRACES_PATH", str(tmp_path / "t.jsonl"))
    monkeypatch.setenv("CLASSIFIER_API_KEY", "x")
    monkeypatch.setenv("CLASSIFIER_BASE_URL", "http://x")
    monkeypatch.setenv("CLASSIFIER_MODEL", "m")
    monkeypatch.setattr(analizador, "_CACHE", None)


def s():
    import dataclasses
    return dataclasses.replace(load_settings(require_secrets=False), traces_path=__import__("pathlib").Path(__import__("os").environ["TRACES_PATH"]))


FRAG = [{"texto": "Least privilege...", "doc_id": "d", "titulo": "Doc", "ubicacion": "p. 1", "distancia": 0.2, "relevante": True}]


def test_extraer_json_con_ruido():
    assert extraer_json('texto {"tipo":"rag"} fin') == {"tipo": "rag"}
    assert extraer_json("sin json") is None
    assert extraer_json("{roto") is None


def test_validar_analisis():
    assert validar_analisis({"tipo": "zzz"}) is None
    assert validar_analisis(None) is None
    r = validar_analisis({"tipo": "tool", "consulta_en": "x", "herramienta": "mal"})
    assert r["herramienta"] is None


def test_saludo_no_llama_nada(monkeypatch):
    monkeypatch.setattr(decidir, "analizar", lambda *a: pytest.fail("no debe llamar a la API"))
    monkeypatch.setattr(decidir, "buscar", lambda *a: pytest.fail("no debe buscar"))
    r = decidir.responder("hola", s())
    assert r["tipo"] == "direct" and r["fuente_decision"] == "regla"


def test_rag(monkeypatch):
    monkeypatch.setattr(decidir, "analizar", lambda *a: ({"tipo": "rag", "consulta_en": "least privilege", "herramienta": None}, "api"))
    monkeypatch.setattr(decidir, "buscar", lambda q, k: FRAG if q == "least privilege" else [])
    monkeypatch.setattr(decidir, "redactar", lambda *a: ("Respuesta: x\nFuentes:\n- [Doc, p. 1]", "m"))
    r = decidir.responder("¿Qué es el principio de menor privilegio?", s())
    assert r["tipo"] == "rag" and r["traza"]["consulta_busqueda"] == "least privilege" and r["traza"]["cita_ok"]


def test_rag_sin_fragmentos_relevantes(monkeypatch):
    monkeypatch.setattr(decidir, "analizar", lambda *a: (None, "error"))
    monkeypatch.setattr(decidir, "buscar", lambda q, k: [{**FRAG[0], "relevante": False}])
    monkeypatch.setattr(decidir, "redactar", lambda *a: pytest.fail("no debe redactar sin fragmentos"))
    assert decidir.responder("¿Qué es IAM?", s())["respuesta"] == decidir.MSG_SIN_CORPUS


def test_tool_ok(monkeypatch):
    args = {"operacion": "sla_compuesto", "expresion": {"serie": [99.9, 99.9, 99.9]}}
    monkeypatch.setattr(decidir, "analizar", lambda *a: ({"tipo": "tool", "consulta_en": "", "herramienta": args}, "api"))
    capturado = {}
    def falso(pregunta, tipo, frag, res, st):
        capturado["res"] = res
        return "Respuesta: ok", "m"
    monkeypatch.setattr(decidir, "redactar", falso)
    r = decidir.responder("Tengo 3 servicios de 99.9% en serie, ¿cuál es el SLA total?", s())
    assert capturado["res"]["ok"] and abs(capturado["res"]["disponibilidad_pct"] - 99.7002999) < 1e-6
    assert r["traza"]["herramienta_ok"] is True


def test_tool_entrada_invalida_no_llama_al_modelo(monkeypatch):
    args = {"operacion": "sla_compuesto", "expresion": {"serie": [150, 99]}}
    monkeypatch.setattr(decidir, "analizar", lambda *a: ({"tipo": "tool", "consulta_en": "", "herramienta": args}, "api"))
    monkeypatch.setattr(decidir, "redactar", lambda *a: pytest.fail("no debe redactar"))
    r = decidir.responder("Calcula 150% y 99% en serie", s())
    assert "fuera de rango" in r["respuesta"]


def test_tool_sin_analisis_pide_datos(monkeypatch):
    monkeypatch.setattr(decidir, "analizar", lambda *a: (None, "error"))
    r = decidir.responder("Calcula el SLA de 99.9% en serie", s())
    assert decidir.MSG_FALTAN_DATOS in r["respuesta"]


def test_sin_regla_decide_llm(monkeypatch):
    monkeypatch.setattr(decidir, "analizar", lambda *a: ({"tipo": "direct", "consulta_en": "", "herramienta": None}, "api"))
    r = decidir.responder("¿Quién ganó el mundial?", s())
    assert r["fuente_decision"] == "llm" and r["respuesta"] == decidir.MSG_FUERA


def test_sin_regla_y_api_caida_usa_respaldo_rag(monkeypatch):
    monkeypatch.setattr(decidir, "analizar", lambda *a: (None, "error"))
    monkeypatch.setattr(decidir, "buscar", lambda q, k: FRAG)
    monkeypatch.setattr(decidir, "redactar", lambda *a: ("Respuesta: x", "m"))
    assert decidir.responder("cuéntame algo", s())["fuente_decision"] == "respaldo"


def test_error_del_modelo_no_tumba_el_agente(monkeypatch):
    from src.llm.client import LLMError
    monkeypatch.setattr(decidir, "analizar", lambda *a: ({"tipo": "rag", "consulta_en": "q", "herramienta": None}, "api"))
    monkeypatch.setattr(decidir, "buscar", lambda q, k: FRAG)
    def roto(*a):
        raise LLMError("límite")
    monkeypatch.setattr(decidir, "redactar", roto)
    r = decidir.responder("¿Qué es IAM?", s())
    assert r["respuesta"] == decidir.MSG_ERROR_MODELO and "error" in r["traza"]


def test_traza_se_escribe(monkeypatch):
    r = decidir.responder("hola", s())
    import json, os
    linea = open(os.environ["TRACES_PATH"], encoding="utf-8").read().splitlines()[-1]
    assert json.loads(linea)["tipo_final"] == "direct"
