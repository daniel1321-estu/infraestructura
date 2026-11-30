"""Compara el modelo BASE y el AJUSTADO en las 10 preguntas de data/comparacion_10.csv.

Condiciones (docs/criterio_comparacion.md): mismas preguntas, mismo prompt de sistema, MISMOS fragmentos y
MISMO resultado de herramienta; solo cambia el modelo que redacta.
  - La parte previa (reglas, analizador, recuperación, herramienta) se ejecuta UNA vez por pregunta.
  - Luego el prompt idéntico se envía a los dos servidores llama.cpp.

Uso (con Chroma en marcha y los dos llama-server abiertos):
  python -m scripts.comparar_modelos --ajustado http://localhost:8081/v1 --base http://localhost:8082/v1
"""
import argparse
import csv
import json
import re
import time
from pathlib import Path

import src.agent.decidir as decidir
from src.agent.prompts import SYSTEM_PROMPT, construir_prompt_usuario
from src.agent.validar import (HERRAMIENTA, _citas, _numeros, _numeros_del_resultado, validar_respuesta)
from src.config import load_settings
from src.llm.client import LLMError, chat

CRITERIOS = ["formato", "estructura", "herramienta", "citas"]


def preparar(pregunta: str, s) -> dict:
    """Ejecuta el agente hasta justo antes de redactar y captura lo que recibiría el redactor."""
    capturado = {}

    def falso_redactar(preg, tipo, fragmentos, resultado, _s):
        capturado.update(pregunta=preg, tipo=tipo, fragmentos=fragmentos, resultado=resultado)
        return "", "captura"

    original = decidir.redactar
    decidir.redactar = falso_redactar
    try:
        salida = decidir.responder(pregunta, s)
    finally:
        decidir.redactar = original
    capturado["tipo_agente"] = salida.get("tipo")
    capturado["respuesta_fija"] = None if capturado.get("tipo") else salida["respuesta"]
    return capturado


def _secciones(t: str):
    cuerpo, _, fuentes = t.partition("Fuentes:")
    _, _, puntos = cuerpo.partition("Puntos clave:")
    return puntos, fuentes


def puntuar(texto: str, cap: dict) -> dict:
    """0/1 por criterio; 'herramienta' es None cuando no aplica."""
    t = (texto or "").strip()
    puntos, fuentes = _secciones(t)
    viñetas = lambda s: len(re.findall(r"^\s*[-•*]\s+\S", s, re.M))
    formato = int(t.startswith("Respuesta:") and "Puntos clave:" in t and "Fuentes:" in t)
    estructura = int(formato == 1 and viñetas(puntos) >= 2 and viñetas(fuentes) >= 1 and len(t) <= 1800)

    res = cap.get("resultado")
    herramienta = None
    if res and res.get("ok"):
        cita_ok = any(HERRAMIENTA.lower() in c.lower() for c in _citas(t))
        objetivo = _numeros_del_resultado(res)
        usa = any(abs(a - b) <= 1e-3 * max(1.0, abs(b)) for a in _numeros(t) for b in objetivo)
        herramienta = int(cita_ok and usa)

    citas = _citas(t)
    validas = {f"{f['titulo']}, {f['ubicacion']}".lower() for f in (cap.get("fragmentos") or [])}
    todas_validas = all(HERRAMIENTA.lower() in c.lower() or c.strip().lower() in validas for c in citas)
    hay_fragmentos = bool(cap.get("fragmentos"))
    cita_fragmento = any(c.strip().lower() in validas for c in citas)
    citas_ok = int(bool(citas) and todas_validas and (cita_fragmento or not hay_fragmentos))
    return {"formato": formato, "estructura": estructura, "herramienta": herramienta, "citas": citas_ok}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ajustado", default="http://localhost:8081/v1")
    ap.add_argument("--base", default="http://localhost:8082/v1")
    ap.add_argument("--preguntas", default="data/comparacion_10.csv")
    ap.add_argument("--temperatura", type=float, default=0.1)
    ap.add_argument("--max-tokens", type=int, default=500)
    ap.add_argument("--salida", default="docs/comparacion")
    a = ap.parse_args()

    s = load_settings(require_secrets=False)
    modelos = {"base": a.base, "ajustado": a.ajustado}
    filas = list(csv.DictReader(open(a.preguntas, encoding="utf-8")))
    registros, md = [], ["# Respuestas lado a lado\n",
                         f"Temperatura {a.temperatura}, max_tokens {a.max_tokens}, mismo prompt y mismos fragmentos.\n"]

    for r in filas:
        print(f"{r['id']}: preparando...", flush=True)
        cap = preparar(r["pregunta"], s)
        if not cap.get("tipo"):
            print("   (el agente respondió sin redactor; se omite)", cap.get("respuesta_fija"))
            continue
        mensajes = [{"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": construir_prompt_usuario(
                        cap["pregunta"], cap["tipo"], cap["fragmentos"], cap["resultado"])}]
        md += [f"\n## {r['id']} · {r['pregunta']}\n", f"Tipo: `{cap['tipo']}` · esperado: {r.get('esperado', '')}\n"]
        for nombre, url in modelos.items():
            t0 = time.time()
            try:
                texto = chat(url, "x", "x", mensajes, temperature=a.temperatura, max_tokens=a.max_tokens,
                             timeout=600, reintentos=1)
                error = ""
            except LLMError as e:
                texto, error = "", str(e)
            ms = int((time.time() - t0) * 1000)
            p = puntuar(texto, cap)
            problemas = validar_respuesta(texto, cap["tipo"], cap["fragmentos"], cap["resultado"], cap["pregunta"]) if texto else ["sin respuesta"]
            registros.append({"id": r["id"], "modelo": nombre, "tipo": cap["tipo"], **p,
                              "validador_ok": int(not [x for x in problemas if not x.startswith("REVISAR")]),
                              "problemas": " | ".join(problemas), "latencia_ms": ms, "error": error,
                              "palabras": len(texto.split())})
            md += [f"\n### {nombre} ({ms} ms)\n", "```", texto or f"[ERROR] {error}", "```\n",
                   f"Puntuación: {p} · Problemas del validador: {problemas or 'ninguno'}\n"]
            print(f"   {nombre:9s} {ms:6d} ms  {p}", flush=True)

    base = Path(a.salida)
    base.parent.mkdir(parents=True, exist_ok=True)
    with open(f"{a.salida}_resultados.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(registros[0].keys()))
        w.writeheader(); w.writerows(registros)
    Path(f"{a.salida}_respuestas.md").write_text("\n".join(md), encoding="utf-8")

    print("\n=== RESUMEN (puntos obtenidos / posibles) ===")
    for nombre in modelos:
        rs = [x for x in registros if x["modelo"] == nombre]
        tot = pos = 0
        partes = []
        for c in CRITERIOS:
            v = [x[c] for x in rs if x[c] is not None]
            tot += sum(v); pos += len(v)
            partes.append(f"{c} {sum(v)}/{len(v)}")
        lat = sorted(x["latencia_ms"] for x in rs)
        print(f"{nombre:9s} TOTAL {tot}/{pos} | " + " | ".join(partes) +
              f" | validador estricto OK {sum(x['validador_ok'] for x in rs)}/{len(rs)}"
              f" | latencia mediana {lat[len(lat)//2]} ms, máx {lat[-1]} ms")
    print(f"\nGuardado: {a.salida}_resultados.csv y {a.salida}_respuestas.md")


if __name__ == "__main__":
    main()
