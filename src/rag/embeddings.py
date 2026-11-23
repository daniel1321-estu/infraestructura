"""Embeddings locales (sentence-transformers). Los modelos e5 exigen prefijos."""
from functools import lru_cache

from src.config import load_settings


@lru_cache(maxsize=1)
def _modelo():
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(load_settings(require_secrets=False).embeddings_model)


def _es_e5() -> bool:
    return "e5" in load_settings(require_secrets=False).embeddings_model.lower()


def embed_pasajes(textos: list[str]) -> list[list[float]]:
    if _es_e5():
        textos = [f"passage: {t}" for t in textos]
    return _modelo().encode(textos, normalize_embeddings=True, show_progress_bar=False).tolist()


def embed_consulta(texto: str) -> list[float]:
    if _es_e5():
        texto = f"query: {texto}"
    return _modelo().encode([texto], normalize_embeddings=True)[0].tolist()
