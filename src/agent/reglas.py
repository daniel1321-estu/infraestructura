"""Clasificación por REGLAS explícitas (primera etapa de la lógica de decisión).

Devuelve una Decision o None. None significa "las reglas no pueden decidir":
entonces se pregunta al modelo por API.

Orden de las reglas (el primero que se cumple gana):
  R1  saludo/agradecimiento (el mensaje ENTERO es un saludo)      -> direct
  R2  pide cálculo (hay números y señales de cálculo de SLA)      -> tool
      (salvo que sea una pregunta definicional: "¿Qué es un SLA de 99.9%?" va a rag)
      R2b ... y además pide explicar/justificar                    -> rag_tool
  R3  menciona un tema de la materia, sin pedir cálculo           -> rag
  R4  nada de lo anterior                                          -> None (decide el modelo)
"""
import re
import unicodedata
from dataclasses import dataclass


@dataclass(frozen=True)
class Decision:
    tipo: str      # rag | tool | rag_tool | direct
    motivo: str    # código corto de la regla que decidió
    subtipo: str = ""


def normalizar(texto: str) -> str:
    t = unicodedata.normalize("NFD", texto.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"[¿?¡!]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


SALUDO = re.compile(
    r"^(hola|holi|buenas|buenos dias|buenas tardes|buenas noches|hey|hi|saludos|gracias|muchas gracias|"
    r"ok|vale|listo|chao|adios|ayuda|help|/start|/help|que tal|como estas)( [a-z]+)?[\s.,!]*$"
)

DOMINIO = [
    "responsabilidad compartida", "shared responsibility", "iaas", "paas", "saas", "nube", "cloud",
    "proveedor", "iam", "privilegio", "privilegios", "least privilege", "rol", "roles", "politica",
    "politicas", "permiso", "permisos", "rbac", "mfa", "autenticacion", "autorizacion", "credencial",
    "credenciales", "zero trust", "separacion de funciones", "sla", "slo", "sli", "disponibilidad",
    "nueves", "redundancia", "downtime", "caida", "error budget", "presupuesto de error", "dependencia",
    "dependencias", "serie", "paralelo", "compuesto", "uptime", "alta disponibilidad", "usuarios", "acceso",
]
_DOMINIO_RE = re.compile(r"\b(" + "|".join(re.escape(k) for k in DOMINIO) + r")\b")

_PCT = re.compile(r"\d+(?:[.,]\d+)?\s*%")
_NUM = re.compile(r"\d")
_NUM_DISP = re.compile(r"\b\d{2,3}(?:[.,]\d+)?\b")
_VERBO_CALCULO = re.compile(
    r"\b(calcula|calcular|calcule|calculame|cuanto|cuantos|cuanta|cual es el sla|cual seria|"
    r"cual es la disponibilidad|resultado)\b")
_PALABRA_CALCULO = re.compile(r"\b(serie|paralelo|downtime|nueves|disponibilidad|sla|compuesto|caida|redundante)\b")
_UNIDAD_TIEMPO = re.compile(r"\b(minutos|minuto|horas|hora|segundos|dias)\b")
_TEMA_DISP = re.compile(r"\b(disponibilidad|sla|caida|downtime|nueves|uptime)\b")
_EXPLICA = re.compile(r"\b(explica|explicame|explicar|por que|porque|que significa|justifica|razona|"
                      r"que implica|que quiere decir)\b")


# Pregunta DEFINICIONAL ("¿Qué es un SLA de 99.9%?"): lleva un porcentaje pero no pide calcular nada.
_DEFINICIONAL = re.compile(r"^(que es|que son|define|definicion de|en que consiste)\b")
_CALCULO_EXPLICITO = re.compile(
    r"\b(calcula|calcular|calcule|cuanto|cuantos|cuanta|resultado|serie|paralelo|downtime|redundante|"
    r"minutos|horas|segundos|dias)\b")


def es_definicional(t: str) -> bool:
    """t ya normalizado. Corrección de la decisión errónea documentada en docs/trazas (caso T11)."""
    return bool(_DEFINICIONAL.match(t)) and not _CALCULO_EXPLICITO.search(t)


def pide_calculo(t: str) -> bool:
    """t ya normalizado."""
    if _PCT.search(t) and (_VERBO_CALCULO.search(t) or _PALABRA_CALCULO.search(t)):
        return True
    if _NUM.search(t) and _UNIDAD_TIEMPO.search(t) and _TEMA_DISP.search(t):
        return True
    if _NUM_DISP.search(t) and _VERBO_CALCULO.search(t) and _PALABRA_CALCULO.search(t):
        return True
    return False


def clasificar_por_reglas(pregunta: str) -> Decision | None:
    t = normalizar(pregunta)
    if SALUDO.match(t):                                              # R1
        return Decision("direct", "R1_saludo", subtipo="saludo")
    if pide_calculo(t) and not es_definicional(t):                   # R2
        if _EXPLICA.search(t):                                       # R2b
            return Decision("rag_tool", "R2b_calculo_y_explicacion")
        return Decision("tool", "R2_calculo")
    if _DOMINIO_RE.search(t):                                        # R3
        return Decision("rag", "R3_tema_de_la_materia")
    return None                                                      # R4
