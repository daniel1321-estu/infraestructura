"""Calculadora de disponibilidad y SLA compuesto.

Convenciones (declaradas, para el README):
- Entradas en PORCENTAJE (0-100). No se aceptan fracciones tipo 0.999 como porcentaje:
  0.999 se interpreta como 0.999 %.
- Año = 365 días; mes = año/12 (30,4167 días); semana = 7 días; día = 24 h.
- Serie: todos los componentes deben funcionar  -> A = A1 * A2 * ... * An
- Paralelo: basta con que uno funcione           -> A = 1 - (1-A1)(1-A2)...(1-An)
- Cálculo con Decimal para no perder precisión en los "nueves".
"""
from decimal import Decimal, getcontext
from math import isfinite

getcontext().prec = 50

MAX_PROFUNDIDAD = 6
MAX_COMPONENTES = 50
MINUTOS_ANIO = Decimal(365 * 24 * 60)
MINUTOS_PERIODO = {
    "anio": MINUTOS_ANIO,
    "mes": MINUTOS_ANIO / 12,
    "semana": Decimal(7 * 24 * 60),
    "dia": Decimal(24 * 60),
}


class ErrorValidacion(ValueError):
    """Entrada inválida para la herramienta."""


def _porcentaje_a_fraccion(valor) -> Decimal:
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ErrorValidacion(f"Disponibilidad inválida: {valor!r}. Debe ser un número entre 0 y 100.")
    if not isfinite(valor):
        raise ErrorValidacion("La disponibilidad no puede ser NaN ni infinito.")
    if valor < 0 or valor > 100:
        raise ErrorValidacion(f"Disponibilidad fuera de rango: {valor}. Debe estar entre 0 y 100.")
    return Decimal(str(valor)) / 100


def _evaluar(expr, profundidad: int = 0) -> Decimal:
    if profundidad > MAX_PROFUNDIDAD:
        raise ErrorValidacion(f"Expresión demasiado anidada (máximo {MAX_PROFUNDIDAD} niveles).")
    if isinstance(expr, dict):
        if len(expr) != 1:
            raise ErrorValidacion("Cada nodo debe tener exactamente una clave: 'serie' o 'paralelo'.")
        (operador, hijos), = expr.items()
        if operador not in ("serie", "paralelo"):
            raise ErrorValidacion(f"Operador desconocido: {operador!r}. Use 'serie' o 'paralelo'.")
        if not isinstance(hijos, list) or not hijos:
            raise ErrorValidacion(f"'{operador}' requiere una lista no vacía de componentes.")
        if len(hijos) > MAX_COMPONENTES:
            raise ErrorValidacion(f"Demasiados componentes (máximo {MAX_COMPONENTES}).")
        valores = [_evaluar(h, profundidad + 1) for h in hijos]
        if operador == "serie":
            r = Decimal(1)
            for v in valores:
                r *= v
            return r
        fallo = Decimal(1)
        for v in valores:
            fallo *= (1 - v)
        return 1 - fallo
    return _porcentaje_a_fraccion(expr)


METODO_SLA = ("serie: A = A1 x A2 x ... x An (todos deben funcionar); "
              "paralelo: A = 1 - (1-A1)(1-A2)...(1-An) (basta que uno funcione)")
METODO_DOWNTIME = "downtime = (1 - disponibilidad) x duración del periodo (año = 365 días; mes = año/12)"


def sla_compuesto(expresion) -> dict:
    """expresion: número | {"serie": [...]} | {"paralelo": [...]}"""
    fraccion = _evaluar(expresion)
    pct = fraccion * 100
    return {"disponibilidad_pct": float(pct), "disponibilidad_texto": _formato_pct(pct),
            "metodo": METODO_SLA, **_downtime(fraccion)}


def _formato_pct(pct: Decimal) -> str:
    if pct == 100:
        return "100 %"
    indisp = 100 - pct
    # decimales suficientes para ver los nueves (mínimo 2)
    decimales = 2
    while decimales < 12 and indisp * (Decimal(10) ** decimales) < 10:
        decimales += 1
    return f"{pct:.{decimales + 1}f} %"


def _downtime(fraccion: Decimal) -> dict:
    indisp = 1 - fraccion
    return {"downtime_minutos": {p: float(indisp * m) for p, m in MINUTOS_PERIODO.items()},
            "downtime_legible": {p: _humano(indisp * m) for p, m in MINUTOS_PERIODO.items()}}


def _humano(minutos: Decimal) -> str:
    seg = minutos * 60
    if seg == 0:
        return "0 s"
    if seg < 1:
        return f"{float(seg * 1000):.2f} ms"
    if seg < 60:
        return f"{float(seg):.2f} s"
    if minutos < 60:
        return f"{float(minutos):.2f} min"
    if minutos < 24 * 60:
        return f"{float(minutos / 60):.2f} h"
    return f"{float(minutos / (24 * 60)):.2f} días"


def downtime(disponibilidad_pct) -> dict:
    fraccion = _porcentaje_a_fraccion(disponibilidad_pct)
    return {"disponibilidad_texto": _formato_pct(fraccion * 100), "metodo": METODO_DOWNTIME, **_downtime(fraccion)}


def disponibilidad_desde_downtime(minutos, periodo: str) -> dict:
    if periodo not in MINUTOS_PERIODO:
        raise ErrorValidacion(f"Periodo inválido: {periodo!r}. Use: {', '.join(MINUTOS_PERIODO)}.")
    if isinstance(minutos, bool) or not isinstance(minutos, (int, float)) or not isfinite(minutos):
        raise ErrorValidacion(f"Minutos inválidos: {minutos!r}.")
    total = MINUTOS_PERIODO[periodo]
    if minutos < 0 or Decimal(str(minutos)) > total:
        raise ErrorValidacion(f"Los minutos deben estar entre 0 y {float(total):.2f} para el periodo '{periodo}'.")
    fraccion = 1 - Decimal(str(minutos)) / total
    return {"disponibilidad_pct": float(fraccion * 100), "disponibilidad_texto": _formato_pct(fraccion * 100),
            "metodo": "disponibilidad = 1 - minutos_de_caida / minutos_del_periodo"}


def ejecutar_herramienta(args: dict) -> dict:
    """Punto de entrada para el agente: nunca lanza excepciones por mala entrada."""
    try:
        if not isinstance(args, dict):
            raise ErrorValidacion("Los argumentos deben ser un objeto JSON.")
        op = args.get("operacion")
        if op == "sla_compuesto":
            return {"ok": True, "operacion": op, **sla_compuesto(args.get("expresion"))}
        if op == "downtime":
            return {"ok": True, "operacion": op, **downtime(args.get("disponibilidad"))}
        if op == "inversa":
            return {"ok": True, "operacion": op, **disponibilidad_desde_downtime(args.get("minutos"), args.get("periodo"))}
        raise ErrorValidacion("Operación desconocida. Use 'sla_compuesto', 'downtime' o 'inversa'.")
    except ErrorValidacion as e:
        return {"ok": False, "error": str(e)}
