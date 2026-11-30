import csv
import json

import pytest

from src.agent.validar import validar_respuesta
from src.config import ROOT
from src.tools.sla import ejecutar_herramienta

FR = [{"titulo": "Security best practices in IAM", "ubicacion": "Apply least-privilege permissions", "texto": "x"}]
OK_RAG = ("Respuesta: Dar solo los permisos necesarios.\nPuntos clave:\n- Reduce el riesgo.\nFuentes:\n"
          "- [Security best practices in IAM, Apply least-privilege permissions]")


def test_respuesta_rag_valida():
    assert validar_respuesta(OK_RAG, "rag", FR, None) == []


def test_formato_incorrecto():
    assert "no empieza con 'Respuesta:'" in validar_respuesta("hola", "rag", FR, None)
    assert any("Puntos clave" in p for p in validar_respuesta("Respuesta: x\nFuentes:\n- [Security best practices in IAM, a]", "rag", FR, None))


def test_cita_inventada():
    mala = OK_RAG.replace("Security best practices in IAM", "Libro inventado")
    assert any("inexistente" in p for p in validar_respuesta(mala, "rag", FR, None))


def test_fallback_valido_y_con_citas():
    ok = "Respuesta: No encontré información suficiente en el corpus.\nFuentes:\n"
    assert validar_respuesta(ok, "rag", FR, None) == []
    con = ok + "- [Security best practices in IAM, x]"
    assert validar_respuesta(con, "rag", FR, None)


def test_tool_usa_numeros_del_resultado():
    res = ejecutar_herramienta({"operacion": "sla_compuesto", "expresion": {"serie": [99.9, 99.9]}})
    bien = "Respuesta: La disponibilidad es 99.8001 %.\nPuntos clave:\n- x\nFuentes:\n- [Herramienta: calculadora de SLA]"
    mal = bien.replace("99.8001", "95.5")
    assert validar_respuesta(bien, "tool", None, res) == []
    assert any("números" in p for p in validar_respuesta(mal, "tool", None, res))


def test_banco_de_preguntas_consistente():
    ruta = ROOT / "data" / "preguntas_entrenamiento.csv"
    if not ruta.exists():
        pytest.skip("aún no existe el banco de preguntas")
    filas = list(csv.DictReader(ruta.open(encoding="utf-8")))
    facetas = {r["faceta"]: r["particion"] for r in csv.DictReader((ROOT / "data" / "facetas.csv").open(encoding="utf-8"))}
    assert len(filas) >= 100
    for f in filas:
        assert facetas.get(f["faceta"]) == "entrenamiento", f"faceta no permitida en entrenamiento: {f['faceta']}"
        if f["herramienta_json"]:
            ok = ejecutar_herramienta(json.loads(f["herramienta_json"]))["ok"]
            assert ok == (f["faceta"] != "calculo_con_datos_invalidos"), f["id"]


FR2 = [{"titulo": "AWS Shared Responsibility Model", "ubicacion": "Overview", "texto": "AWS operates the host operating system and the customer manages the guest operating system"}]


def test_cita_con_fragmento_n_es_rechazada():
    t = ("Respuesta: El cliente parchea el sistema operativo invitado.\nPuntos clave:\n- a\nFuentes:\n"
         "- [AWS Shared Responsibility Model, Overview, fragmento 1]")
    assert any("formato incorrecto" in p for p in validar_respuesta(t, "rag", FR2, None, "¿Quién parchea?"))


def test_cita_exacta_es_valida():
    t = ("Respuesta: El cliente parchea el sistema operativo invitado.\nPuntos clave:\n- a\nFuentes:\n"
         "- [AWS Shared Responsibility Model, Overview]")
    assert validar_respuesta(t, "rag", FR2, None, "¿Quién parchea?") == []


def test_termino_ajeno_al_contexto_se_marca():
    t = ("Respuesta: Aplica a servicios IaaS como Amazon EC2.\nPuntos clave:\n- a\nFuentes:\n"
         "- [AWS Shared Responsibility Model, Overview]")
    p = validar_respuesta(t, "rag", FR2, None, "¿Quién parchea?")
    assert any("EC2" in x for x in p)


def test_citas_repetidas():
    t = ("Respuesta: x\nPuntos clave:\n- a\nFuentes:\n- [AWS Shared Responsibility Model, Overview]\n"
         "- [AWS Shared Responsibility Model, Overview]")
    assert any("repetidas" in x for x in validar_respuesta(t, "rag", FR2, None))
