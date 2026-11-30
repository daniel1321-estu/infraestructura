"""Validación automática de respuestas (para el dataset y para medir en la comparación)."""
import json
import re

TERMINOS_PERMITIDOS = {"sla", "slo", "sli"}          # temas centrales del agente
_VARIABLE = re.compile(r"^A[0-9₀-₉n]+$")             # variables de las fórmulas: A1, A₂, An...
FALLBACK = "No encontré información suficiente en el corpus"
HERRAMIENTA = "Herramienta: calculadora de SLA"
_NUM = re.compile(r"\d+(?:[.,]\d+)?")


def _numeros(texto: str) -> list[float]:
    out = []
    for m in _NUM.findall(texto):
        try:
            out.append(float(m.replace(",", ".")))
        except ValueError:
            pass
    return out


def _numeros_del_resultado(res: dict) -> list[float]:
    nums: list[float] = []

    def rec(x):
        if isinstance(x, bool):
            return
        if isinstance(x, (int, float)):
            nums.append(float(x))
        elif isinstance(x, str):
            nums.extend(_numeros(x))
        elif isinstance(x, dict):
            for k, v in x.items():
                if k != "metodo":
                    rec(v)
    rec(res)
    return nums


def _citas(texto: str) -> list[str]:
    _, _, resto = texto.partition("Fuentes:")
    return re.findall(r"\[([^\]]+)\]", resto)


def validar_respuesta(texto: str, tipo: str, fragmentos: list[dict] | None, resultado: dict | None,
                      pregunta: str = "") -> list[str]:
    """Devuelve la lista de problemas (vacía = válida)."""
    problemas = []
    t = (texto or "").strip()
    if not t.startswith("Respuesta:"):
        problemas.append("no empieza con 'Respuesta:'")
    if len(t) > 1800:
        problemas.append("demasiado larga")
    es_fallback = FALLBACK.lower() in t.lower()
    herramienta_ok = bool(resultado and resultado.get("ok"))
    if es_fallback and not herramienta_ok:
        if _citas(t):
            problemas.append("el fallback no debe citar fuentes")
        return problemas
    if "Puntos clave:" not in t:
        problemas.append("falta 'Puntos clave:'")
    if "Fuentes:" not in t:
        problemas.append("falta 'Fuentes:'")
        return problemas
    citas = _citas(t)
    validas = {f"{f['titulo']}, {f['ubicacion']}".lower() for f in (fragmentos or [])}
    if herramienta_ok:
        if not any(HERRAMIENTA.lower() in c.lower() for c in citas):
            problemas.append("falta citar la herramienta")
        objetivo = _numeros_del_resultado(resultado)
        encontrados = _numeros(t)
        if not any(abs(a - b) <= 1e-3 * max(1.0, abs(b)) for a in encontrados for b in objetivo):
            problemas.append("no usa los números de la herramienta")
    for c in citas:
        if HERRAMIENTA.lower() in c.lower():
            continue
        if c.strip().lower() not in validas:
            problemas.append(f"cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [{c[:70]}]")
    if len(citas) != len(set(c.strip().lower() for c in citas)):
        problemas.append("citas repetidas")
    solo_herramienta = all(HERRAMIENTA.lower() in c.lower() for c in citas)
    error_herramienta = bool(resultado) and not resultado.get("ok")
    if tipo in ("rag", "rag_tool") and fragmentos and solo_herramienta and not herramienta_ok and not error_herramienta:
        problemas.append("no cita ningún fragmento")
    # términos (siglas, productos, cifras con letras) que no aparecen en el contexto -> posible conocimiento propio
    contexto = " ".join([f["texto"] + " " + f["titulo"] for f in (fragmentos or [])]
                        + [json.dumps(resultado or {}, ensure_ascii=False), pregunta or ""]).lower()
    cuerpo = t.split("Fuentes:")[0]
    extraños = sorted({w for w in re.findall(r"\b\w+\b", cuerpo)
                       if len(w) >= 2 and sum(c.isupper() or c.isdigit() for c in w) >= 2
                       and not w.isdigit() and w.lower() not in contexto
                       and w.lower() not in TERMINOS_PERMITIDOS and not _VARIABLE.match(w)})
    if extraños:
        problemas.append(f"REVISAR: términos que no aparecen en los fragmentos ni en la pregunta: {extraños}")
    return problemas
