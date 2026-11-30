import json

from scripts.revalidar_borrador import parsear_fragmentos, parsear_resultado
from src.agent.prompts import construir_prompt_usuario
from src.agent.validar import validar_respuesta
from src.tools.sla import ejecutar_herramienta


def test_ida_y_vuelta_del_prompt():
    frs = [{"titulo": "Azure Well-Architected - Reliability metrics (composite SLAs)", "ubicacion": "Introducción",
            "texto": "SLO is a target."},
           {"titulo": "AWS Shared Responsibility Model", "ubicacion": "Customer responsibility “Security in the Cloud”",
            "texto": "Customer text."}]
    res = ejecutar_herramienta({"operacion": "downtime", "disponibilidad": 99.5})
    user = construir_prompt_usuario("¿?", "rag_tool", frs, res)
    out = parsear_fragmentos(user, [f["titulo"] for f in frs])
    assert [(f["titulo"], f["ubicacion"]) for f in out] == [(f["titulo"], f["ubicacion"]) for f in frs]
    assert parsear_resultado(user)["ok"] is True


def test_variables_de_formula_y_siglas_no_se_marcan():
    res = ejecutar_herramienta({"operacion": "sla_compuesto", "expresion": {"serie": [99.9, 99.9, 99.9]}})
    t = ("Respuesta: Con A₁ × A₂ × A3 la disponibilidad es 99.7003 % y el SLA baja.\nPuntos clave:\n- a\nFuentes:\n"
         "- [Herramienta: calculadora de SLA]")
    assert validar_respuesta(t, "tool", None, res, "Calcula 99.9% en serie") == []


def test_error_de_herramienta_no_exige_citar_fragmentos():
    res = ejecutar_herramienta({"operacion": "downtime", "disponibilidad": 250})
    fr = [{"titulo": "Doc", "ubicacion": "p. 1", "texto": "x"}]
    t = "Respuesta: El valor 250 está fuera de rango; usa un porcentaje entre 0 y 100.\nPuntos clave:\n- corrige el dato\nFuentes:\n"
    assert validar_respuesta(t, "rag_tool", fr, res, "250%") == []


def test_cita_inventada_sigue_marcandose():
    fr = [{"titulo": "Doc", "ubicacion": "p. 1", "texto": "x"}]
    t = "Respuesta: x\nPuntos clave:\n- a\nFuentes:\n- [Doc, Service Level Terminology]"
    assert any("inexistente" in p for p in validar_respuesta(t, "rag", fr, None))
