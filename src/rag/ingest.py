"""Ingesta del corpus: lee corpus/fuentes.csv, fragmenta y guarda en Chroma.

Uso:  python -m src.rag.ingest            (reconstruye la colección)
      python -m src.rag.ingest --dry-run  (solo muestra conteos, sin Chroma ni embeddings)
"""
import argparse
import csv
from pathlib import Path

from src.config import ROOT
from src.rag.chunking import fragmentar
from src.rag.loaders import cargar

RAW = ROOT / "corpus" / "raw"
FUENTES = ROOT / "corpus" / "fuentes.csv"


def construir_fragmentos() -> tuple[list[str], list[str], list[dict]]:
    ids, textos, metas = [], [], []
    with FUENTES.open(encoding="utf-8", newline="") as f:
        for fila in csv.DictReader(f):
            ruta = RAW / fila["archivo"]
            if not ruta.exists():
                print(f"[OMITIDO] {fila['doc_id']}: falta {ruta.name}")
                continue
            n = 0
            for ubicacion, texto in cargar(ruta):
                for trozo in fragmentar(texto):
                    ids.append(f"{fila['doc_id']}-{n:04d}")
                    textos.append(trozo)
                    metas.append({
                        "doc_id": fila["doc_id"],
                        "titulo": fila["titulo"],
                        "tema": fila["tema"],
                        "ubicacion": ubicacion,
                    })
                    n += 1
            print(f"[OK] {fila['doc_id']}: {n} fragmentos")
    return ids, textos, metas


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    ids, textos, metas = construir_fragmentos()
    print(f"Total: {len(ids)} fragmentos")
    if args.dry_run or not ids:
        return

    from src.rag.embeddings import embed_pasajes
    from src.rag.store import get_collection

    col = get_collection(reset=True)
    LOTE = 64
    for i in range(0, len(ids), LOTE):
        col.add(
            ids=ids[i : i + LOTE],
            documents=textos[i : i + LOTE],
            metadatas=metas[i : i + LOTE],
            embeddings=embed_pasajes(textos[i : i + LOTE]),
        )
    print(f"Guardados {col.count()} fragmentos en Chroma.")


if __name__ == "__main__":
    main()
