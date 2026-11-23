"""Verifica que NINGUNA pregunta de evaluación/comparación aparezca (literal ni reformulada) en el dataset.

Uso:  python -m scripts.verificar_fuga [--umbral 0.88] [--sin-embeddings]
Compara data/train.jsonl contra data/eval_rag.csv y data/comparacion_10.csv con tres filtros:
  1) coincidencia exacta tras normalizar  2) similitud de palabras (Jaccard)  3) similitud de embeddings (coseno)
Sale con código 1 si encuentra posibles fugas. Guarda el informe en docs/informe_fuga.md.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

from src.agent.reglas import normalizar
from src.config import ROOT

UMBRAL_JACCARD = 0.6


def jaccard(a: str, b: str) -> float:
    A, B = set(normalizar(a).split()), set(normalizar(b).split())
    return len(A & B) / len(A | B) if A and B else 0.0


def buscar_fugas(entrenamiento: list[str], evaluacion: list[tuple[str, str]], umbral_emb: float | None, embed=None):
    """evaluacion: lista de (origen, pregunta). Devuelve lista de (origen, preg_eval, preg_train, motivo, valor)."""
    fugas = []
    normalizadas = [normalizar(p) for p in entrenamiento]
    emb_tr = emb_ev = None
    if umbral_emb is not None and embed is not None and entrenamiento and evaluacion:
        emb_tr = embed(entrenamiento)
        emb_ev = embed([p for _, p in evaluacion])
    for i, (origen, preg) in enumerate(evaluacion):
        n = normalizar(preg)
        for j, t in enumerate(entrenamiento):
            if n == normalizadas[j]:
                fugas.append((origen, preg, t, "idéntica", 1.0))
                continue
            jac = jaccard(preg, t)
            if jac >= UMBRAL_JACCARD:
                fugas.append((origen, preg, t, "palabras similares", round(jac, 2)))
                continue
            if emb_tr is not None:
                cos = sum(x * y for x, y in zip(emb_ev[i], emb_tr[j]))   # vectores normalizados
                if cos >= umbral_emb:
                    fugas.append((origen, preg, t, "significado similar", round(cos, 3)))
    return fugas


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--umbral", type=float, default=0.88)
    ap.add_argument("--sin-embeddings", action="store_true")
    args = ap.parse_args()

    ruta_train = ROOT / "data" / "train.jsonl"
    if not ruta_train.exists():
        raise SystemExit("No existe data/train.jsonl")
    entrenamiento = [json.loads(l)["pregunta"] for l in ruta_train.read_text(encoding="utf-8").splitlines() if l.strip()]
    evaluacion = []
    for nombre in ("eval_rag.csv", "comparacion_10.csv"):
        ruta = ROOT / "data" / nombre
        if ruta.exists():
            evaluacion += [(nombre, f["pregunta"]) for f in csv.DictReader(ruta.open(encoding="utf-8", newline=""))]

    embed = None
    if not args.sin_embeddings:
        from src.rag.embeddings import embed_pasajes as embed
    fugas = buscar_fugas(entrenamiento, evaluacion, None if args.sin_embeddings else args.umbral, embed)

    lineas = ["# Informe de verificación de fuga de datos", "",
              f"- Preguntas de entrenamiento: {len(entrenamiento)}",
              f"- Preguntas de evaluación/comparación: {len(evaluacion)}",
              f"- Filtros: exacta, Jaccard ≥ {UMBRAL_JACCARD}, "
              + ("sin embeddings" if args.sin_embeddings else f"coseno de embeddings ≥ {args.umbral}"),
              f"- Posibles fugas encontradas: {len(fugas)}", ""]
    for origen, pe, pt, motivo, valor in fugas:
        lineas += [f"- [{origen}] ({motivo}, {valor})", f"  - evaluación: {pe}", f"  - entrenamiento: {pt}"]
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "informe_fuga.md").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print("\n".join(lineas))
    sys.exit(1 if fugas else 0)


if __name__ == "__main__":
    main()
