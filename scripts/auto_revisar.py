"""Revisión AUTOMÁTICA del borrador: validador + modelo juez + muestra para auditoría humana.

Uso:  python -m scripts.auto_revisar                 (usa el modelo juez; reanuda si se corta)
      python -m scripts.auto_revisar --sin-juez      (solo validador automático, sin gastar API)
      python -m scripts.auto_revisar --pausa 4 --muestra 25

Un ejemplo se ACEPTA solo si:  (1) pasa el validador (formato, citas exactas, números de la herramienta,
sin términos ajenos)  y  (2) el juez dice que todas sus afirmaciones están respaldadas por los fragmentos.
Modelo juez: JUEZ_MODEL en .env (si no existe, CLASSIFIER_MODEL). Conviene que sea DISTINTO del profesor.

Salidas:  data/revision.json      decisiones (mismo formato que revisar_dataset)
          data/revision_auto.json motivo de cada rechazo
          data/juez.jsonl         veredictos del juez (caché)
          data/train.jsonl        aceptados
          docs/muestra_auditoria.md  muestra aleatoria para que la audites tú
"""
import argparse
import json
import os
import random
import time

from src.agent.analizador import extraer_json
from src.config import ROOT, load_settings
from src.llm.client import LLMError, chat

BORRADOR = ROOT / "data" / "train_borrador.jsonl"
DECISIONES = ROOT / "data" / "revision.json"
MOTIVOS = ROOT / "data" / "revision_auto.json"
CACHE_JUEZ = ROOT / "data" / "juez.jsonl"
FINAL = ROOT / "data" / "train.jsonl"
MUESTRA = ROOT / "docs" / "muestra_auditoria.md"

PROMPT_JUEZ = """Eres un verificador estricto. Recibes un mensaje de usuario con la PREGUNTA, los FRAGMENTOS recuperados (y a veces un RESULTADO_HERRAMIENTA) y, aparte, una RESPUESTA.
Decide si TODAS las afirmaciones de la RESPUESTA están respaldadas por los FRAGMENTOS o por el RESULTADO_HERRAMIENTA.
- Una afirmación con datos, términos, productos o ejemplos que NO aparecen en ellos, NO está respaldada.
- Si la RESPUESTA dice que no encontró información suficiente en el corpus, es fiel solo si los FRAGMENTOS realmente no responden la pregunta.
- Si hay RESULTADO_HERRAMIENTA con ok=false, es fiel una respuesta que explica el error y pide datos corregidos.
Devuelve SOLO un JSON: {"fiel": true|false, "no_respaldado": ["afirmación 1", "..."]}"""


def parsear_veredicto(texto: str) -> dict | None:
    obj = extraer_json(texto or "")
    if not obj or not isinstance(obj.get("fiel"), bool):
        return None
    lista = obj.get("no_respaldado") or []
    return {"fiel": obj["fiel"], "no_respaldado": [str(x) for x in lista] if isinstance(lista, list) else []}


def decidir(validacion_ok: bool, veredicto: dict | None, usar_juez: bool) -> tuple[str, str]:
    """Devuelve ('a'|'r', motivo)."""
    if not validacion_ok:
        return "r", "no pasa el validador"
    if not usar_juez:
        return "a", "validador"
    if veredicto is None:
        return "r", "el juez no pudo evaluar"
    if not veredicto["fiel"]:
        return "r", "juez: " + "; ".join(veredicto["no_respaldado"])[:300]
    return "a", "validador + juez"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sin-juez", action="store_true")
    ap.add_argument("--pausa", type=float, default=3.0)
    ap.add_argument("--muestra", type=int, default=25)
    args = ap.parse_args()

    reg = [json.loads(l) for l in BORRADOR.read_text(encoding="utf-8").splitlines() if l.strip()]
    s = load_settings(require_secrets=False)
    modelo = os.getenv("JUEZ_MODEL") or s.classifier_model
    cache = {}
    if CACHE_JUEZ.exists():
        cache = {json.loads(l)["id"]: json.loads(l) for l in CACHE_JUEZ.read_text(encoding="utf-8").splitlines() if l.strip()}
    usar_juez = not args.sin_juez
    if usar_juez and not (s.classifier_api_key and s.classifier_base_url and modelo):
        raise SystemExit("Falta la configuración del modelo (CLASSIFIER_*/JUEZ_MODEL) o usa --sin-juez")
    if usar_juez:
        print(f"Modelo juez: {modelo} | ya evaluados: {len(cache)}")

    extra = {"reasoning_effort": s.classifier_reasoning_effort} if s.classifier_reasoning_effort else None
    for i, r in enumerate(reg, start=1):
        if not usar_juez or not r["validacion"]["ok"] or r["id"] in cache:
            continue
        mensaje = f"{r['messages'][1]['content']}\n\n--- RESPUESTA ---\n{r['messages'][2]['content']}"
        try:
            crudo = chat(s.classifier_base_url, s.classifier_api_key, modelo,
                         [{"role": "system", "content": PROMPT_JUEZ}, {"role": "user", "content": mensaje}],
                         temperature=0.0, max_tokens=1000, extra=extra)
        except LLMError as e:
            print(f"[{r['id']}] ERROR: {e} -> se detiene; vuelve a ejecutar para reanudar.")
            break
        v = parsear_veredicto(crudo) or {"fiel": None, "no_respaldado": []}
        cache[r["id"]] = {"id": r["id"], **v, "juez": modelo}
        with CACHE_JUEZ.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(cache[r["id"]], ensure_ascii=False) + "\n")
        print(f"[{i}/{len(reg)}] {r['id']} juez: {'FIEL' if v['fiel'] else 'NO FIEL' if v['fiel'] is False else 'sin veredicto'}")
        time.sleep(args.pausa)

    pendientes = [r["id"] for r in reg if usar_juez and r["validacion"]["ok"] and r["id"] not in cache]
    if pendientes:
        print(f"\nAún sin evaluar por el juez: {len(pendientes)}. Vuelve a ejecutar para completar; no se escribe train.jsonl.")
        return

    decisiones, motivos = {}, {}
    for r in reg:
        v = cache.get(r["id"])
        v = None if (v is None or v["fiel"] is None) else v
        d, m = decidir(r["validacion"]["ok"], v, usar_juez)
        decisiones[r["id"]], motivos[r["id"]] = d, m
    DECISIONES.write_text(json.dumps(decisiones, ensure_ascii=False, indent=1), encoding="utf-8")
    MOTIVOS.write_text(json.dumps({k: v for k, v in motivos.items() if decisiones[k] == "r"}, ensure_ascii=False, indent=1), encoding="utf-8")

    aceptados = [r for r in reg if decisiones[r["id"]] == "a"]
    with FINAL.open("w", encoding="utf-8") as fh:
        for r in aceptados:
            fh.write(json.dumps({k: v for k, v in r.items() if k not in ("validacion", "docs_recuperados")}, ensure_ascii=False) + "\n")

    random.seed(7)
    muestra = random.sample(aceptados, min(args.muestra, len(aceptados)))
    MUESTRA.parent.mkdir(exist_ok=True)
    with MUESTRA.open("w", encoding="utf-8") as fh:
        fh.write(f"# Muestra de auditoría ({len(muestra)} de {len(aceptados)} aceptados)\n\n"
                 "Marca cada ejemplo: [x] correcto, o anota el problema. Resultado final: ___ / "
                 f"{len(muestra)} correctos.\n\n")
        for r in muestra:
            fh.write(f"## {r['id']} · {r['tipo']} · {r['faceta']}\n\n- [ ] correcto\n\n**Pregunta:** {r['pregunta']}\n\n"
                     f"**Respuesta del dataset:**\n\n{r['messages'][2]['content']}\n\n"
                     f"<details><summary>Prompt con fragmentos</summary>\n\n```\n{r['messages'][1]['content']}\n```\n</details>\n\n---\n\n")
    por_tipo = {}
    for r in aceptados:
        por_tipo[r["tipo"]] = por_tipo.get(r["tipo"], 0) + 1
    print(f"\nAceptados: {len(aceptados)}/{len(reg)}  {por_tipo}   (mínimo requerido: 100)")
    print(f"Rechazados: {len(reg) - len(aceptados)} -> motivos en {MOTIVOS.name}")
    print(f"Muestra para auditar: {MUESTRA}")


if __name__ == "__main__":
    main()
