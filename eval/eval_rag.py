"""Evaluación del RAG: hit@k.   Uso:
    python -m eval.eval_rag                 # consulta = pregunta original
    python -m eval.eval_rag --traducir      # consulta = traducción al inglés (usa la API)
    python -m eval.eval_rag --k 4

CSV de entrada: data/eval_rag.csv (id, pregunta, respuesta_esperada, doc_id, ubicacion_esperada, faceta).
Acierto: el doc_id esperado aparece entre los k primeros. Si ubicacion_esperada no está vacía,
además debe estar contenida (sin distinguir mayúsculas) en la ubicación del fragmento.
"""
import argparse
import csv
from pathlib import Path

from src.config import ROOT, load_settings


def es_acierto(esperado_doc: str, esperada_ubic: str, recuperados: list[dict]) -> int | None:
    """Devuelve la posición (1..k) del primer acierto, o None."""
    aceptados = {d.strip() for d in esperado_doc.split("|") if d.strip()}   # varios documentos válidos: a|b
    for pos, r in enumerate(recuperados, start=1):
        if r["doc_id"] not in aceptados:
            continue
        if esperada_ubic and esperada_ubic.lower() not in r["ubicacion"].lower():
            continue
        return pos
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=None)
    ap.add_argument("--traducir", action="store_true")
    ap.add_argument("--csv", default=str(ROOT / "data" / "eval_rag.csv"))
    args = ap.parse_args()

    from src.rag.retrieve import retrieve
    s = load_settings(require_secrets=False)
    k = args.k or s.rag_k
    filas = list(csv.DictReader(open(args.csv, encoding="utf-8", newline="")))
    if not filas:
        raise SystemExit("data/eval_rag.csv está vacío.")

    resultados, aciertos = [], 0
    for f in filas:
        consulta = f["pregunta"]
        if args.traducir:
            from src.agent.analizador import analizar
            analisis, estado = analizar(f["pregunta"], "rag", s)
            if analisis and analisis["consulta_en"]:
                consulta = analisis["consulta_en"]
        recuperados = retrieve(consulta, k)
        pos = es_acierto(f["doc_id"], f.get("ubicacion_esperada", "").strip(), recuperados)
        aciertos += pos is not None
        resultados.append({"id": f["id"], "faceta": f.get("faceta", ""), "esperado": f["doc_id"],
                           "acierto": "SI" if pos else "NO", "posicion": pos or "",
                           "recuperados": " | ".join(f"{r['doc_id']}({r['distancia']})" for r in recuperados)})
        print(f"{f['id']:>6}  {'SI' if pos else 'NO'}  esperado={f['doc_id']:<28} pos={pos or '-'}")

    modo = "traducida" if args.traducir else "original"
    print(f"\nhit@{k} (consulta {modo}): {aciertos}/{len(filas)} = {aciertos / len(filas):.0%}")
    salida = ROOT / "eval" / f"resultados_rag_k{k}_{modo}.csv"
    with salida.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(resultados[0].keys()))
        w.writeheader()
        w.writerows(resultados)
    print(f"Guardado: {salida}")


if __name__ == "__main__":
    main()
