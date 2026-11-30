"""Genera el BORRADOR del dataset con un modelo "profesor" por API, usando exactamente el mismo
pipeline del agente (recuperación real + herramienta real + prompts compartidos).

Uso:   python -m scripts.generar_dataset                 (reanuda donde quedó)
       python -m scripts.generar_dataset --limite 10      (prueba corta)
       python -m scripts.generar_dataset --pausa 8        (segundos entre llamadas, por límites de uso)
Modelo profesor: variable TEACHER_MODEL en .env (si no existe, usa CLASSIFIER_MODEL).
Entrada : data/preguntas_entrenamiento.csv
Salida  : data/train_borrador.jsonl  (cada línea trae 'validacion' con problemas detectados)
Ya generadas se omiten, así que puedes repartir la generación en varios días.
"""
import argparse
import csv
import json
import os
import time

from src.agent.prompts import SYSTEM_PROMPT, construir_prompt_usuario
from src.agent.validar import validar_respuesta
from src.config import ROOT, load_settings
from src.llm.client import LLMError, chat
from src.tools.sla import ejecutar_herramienta

ADENDA_PROFESOR = (
    "Instrucciones adicionales para esta generación:\n"
    "- Cada cita debe ser EXACTAMENTE [Título, ubicación] tal como aparece entre paréntesis en FRAGMENTOS, "
    "sin añadir 'fragmento N' ni nada más. Máximo 3 citas, sin repetir.\n"
    "- Usa solo lo que dicen los FRAGMENTOS. No menciones servicios, productos, siglas ni ejemplos que no aparezcan en ellos.\n"
    "- Si FRAGMENTOS no responde la pregunta, usa exactamente la respuesta de la regla 2.\n"
    "- Respuesta de 2 a 5 frases; 2 a 3 puntos clave."
)
ENTRADA = ROOT / "data" / "preguntas_entrenamiento.csv"
SALIDA = ROOT / "data" / "train_borrador.jsonl"


def preparar(fila: dict, s, buscar) -> tuple[str, list | None, dict | None]:
    tipo = fila["tipo"]
    fragmentos = resultado = None
    if fila["herramienta_json"].strip():
        resultado = ejecutar_herramienta(json.loads(fila["herramienta_json"]))
    if tipo in ("rag", "rag_tool"):
        encontrados = buscar(fila["consulta_en"] or fila["pregunta"], s.rag_k)
        fragmentos = [f for f in encontrados if f["relevante"]]
    return tipo, fragmentos, resultado


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limite", type=int, default=None)
    ap.add_argument("--pausa", type=float, default=3.0)
    args = ap.parse_args()

    from src.rag.retrieve import retrieve
    s = load_settings(require_secrets=False)
    modelo = os.getenv("TEACHER_MODEL") or s.classifier_model
    if not (s.classifier_api_key and s.classifier_base_url and modelo):
        raise SystemExit("Falta CLASSIFIER_API_KEY / CLASSIFIER_BASE_URL / modelo en .env")

    hechos = set()
    if SALIDA.exists():
        hechos = {json.loads(l)["id"] for l in SALIDA.read_text(encoding="utf-8").splitlines() if l.strip()}
    filas = [f for f in csv.DictReader(ENTRADA.open(encoding="utf-8", newline="")) if f["id"] not in hechos]
    if args.limite:
        filas = filas[: args.limite]
    print(f"Modelo profesor: {modelo} | pendientes: {len(filas)}")

    extra = {"reasoning_effort": s.classifier_reasoning_effort} if s.classifier_reasoning_effort else None
    for i, fila in enumerate(filas, start=1):
        tipo, fragmentos, resultado = preparar(fila, s, retrieve)
        user = construir_prompt_usuario(fila["pregunta"], tipo, fragmentos, resultado)
        mensajes = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user}]
        mensajes_profesor = [{"role": "system", "content": SYSTEM_PROMPT + "\n\n" + ADENDA_PROFESOR}, mensajes[1]]
        try:
            respuesta = chat(s.classifier_base_url, s.classifier_api_key, modelo, mensajes_profesor,
                             temperature=0.2, max_tokens=1500, extra=extra)
        except LLMError as e:
            print(f"[{fila['id']}] ERROR: {e}  -> se detiene; vuelve a ejecutar más tarde para reanudar.")
            break
        problemas = validar_respuesta(respuesta, tipo, fragmentos, resultado, fila['pregunta'])
        registro = {"id": fila["id"], "faceta": fila["faceta"], "tipo": tipo, "pregunta": fila["pregunta"],
                    "messages": mensajes + [{"role": "assistant", "content": respuesta}],
                    "validacion": {"ok": not problemas, "problemas": problemas},
                    "modelo_profesor": modelo,
                    "docs_recuperados": [f"{f['doc_id']}({f['distancia']})" for f in (fragmentos or [])]}
        with SALIDA.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(registro, ensure_ascii=False) + "\n")
        print(f"[{i}/{len(filas)}] {fila['id']} {tipo:<8} {'OK ' if not problemas else 'REVISAR'} {problemas}")
        time.sleep(args.pausa)


if __name__ == "__main__":
    main()
