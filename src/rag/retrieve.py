"""Recuperación: devuelve los k fragmentos más cercanos con su fuente."""
from src.config import load_settings
from src.rag.embeddings import embed_consulta
from src.rag.store import get_collection


def retrieve(consulta: str, k: int | None = None) -> list[dict]:
    s = load_settings(require_secrets=False)
    k = k or s.rag_k
    res = get_collection().query(
        query_embeddings=[embed_consulta(consulta)],
        n_results=k,
        include=["documents", "metadatas", "distances"],
    )
    salida = []
    for texto, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        salida.append({
            "texto": texto,
            "doc_id": meta["doc_id"],
            "titulo": meta["titulo"],
            "ubicacion": meta["ubicacion"],
            "distancia": round(dist, 4),
            "relevante": dist <= s.rag_max_distance,
        })
    return salida


if __name__ == "__main__":
    import sys

    q = " ".join(sys.argv[1:]) or "¿Qué es el principio de menor privilegio?"
    for r in retrieve(q):
        print(f"[{r['distancia']}] {r['titulo']} ({r['ubicacion']})\n  {r['texto'][:160]}...\n")
