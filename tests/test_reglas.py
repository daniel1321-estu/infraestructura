import pytest

from src.agent.reglas import clasificar_por_reglas


def tipo(q):
    d = clasificar_por_reglas(q)
    return d.tipo if d else None


@pytest.mark.parametrize("q,esperado", [
    ("hola", "direct"),
    ("Gracias", "direct"),
    ("/start", "direct"),
    ("Hola, ¿qué es IAM?", "rag"),
    ("¿Qué es el principio de menor privilegio?", "rag"),
    ("¿Qué es el modelo de responsabilidad compartida en IaaS?", "rag"),
    ("¿Qué es el SLA compuesto?", "rag"),
    ("Explica por qué el SLA en serie es menor que cada componente", "rag"),
    ("Tengo 3 servicios de 99.9% en serie, ¿cuál es el SLA total?", "tool"),
    ("¿Cuánto downtime permite 99.99%?", "tool"),
    ("¿Cuántos nueves son 5 minutos de caída al mes?", "tool"),
    ("Calcula el SLA de dos servidores de 99.95% en paralelo y explica por qué mejora", "rag_tool"),
    ("¿Qué significa 99.9% de disponibilidad?", "rag_tool"),
    ("¿Qué es un SLA de 99.9%?", "rag"),                       # decisión errónea corregida (traza T11)
    ("¿Qué es la disponibilidad del 99.99%?", "rag"),
    ("¿Cuánto downtime permite un SLA de 99.9%?", "tool"),    # sigue siendo cálculo
    ("¿Quién ganó el mundial?", None),
    ("Recomiéndame una receta", None),
])
def test_reglas(q, esperado):
    assert tipo(q) == esperado


def test_motivo_registrado():
    assert clasificar_por_reglas("hola").motivo == "R1_saludo"
    assert clasificar_por_reglas("¿Qué es IAM?").motivo == "R3_tema_de_la_materia"
