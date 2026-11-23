"""Configuración central. Todo se lee de variables de entorno (.env)."""
import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parent.parent


def _req(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Falta la variable de entorno obligatoria: {name}")
    return value


def _bool(name: str, default: bool) -> bool:
    v = os.getenv(name)
    if v is None or v.strip() == "":
        return default
    return v.strip().lower() in ("1", "true", "si", "sí", "yes")


@dataclass(frozen=True)
class Settings:
    telegram_token: str
    classifier_base_url: str
    classifier_api_key: str
    classifier_model: str
    classifier_reasoning_effort: str
    embeddings_provider: str
    embeddings_model: str
    llm_base_url: str
    llm_model: str
    llm_api_key: str
    redactor_backend: str          # "classifier" (API, mientras no hay modelo ajustado) | "llm" (modelo ajustado)
    query_translation: bool
    chroma_host: str
    chroma_port: int
    chroma_collection: str
    rag_k: int
    rag_max_distance: float
    traces_path: Path


def load_settings(require_secrets: bool = True) -> Settings:
    get = _req if require_secrets else (lambda n: os.getenv(n, ""))
    return Settings(
        telegram_token=get("TELEGRAM_BOT_TOKEN"),
        classifier_base_url=os.getenv("CLASSIFIER_BASE_URL", ""),
        classifier_api_key=get("CLASSIFIER_API_KEY"),
        classifier_model=get("CLASSIFIER_MODEL"),
        classifier_reasoning_effort=os.getenv("CLASSIFIER_REASONING_EFFORT", "low"),
        embeddings_provider=os.getenv("EMBEDDINGS_PROVIDER", "local"),
        embeddings_model=os.getenv("EMBEDDINGS_MODEL", "intfloat/multilingual-e5-base"),
        llm_base_url=os.getenv("LLM_BASE_URL", "http://localhost:8080/v1"),
        llm_model=os.getenv("LLM_MODEL", "modelo-ajustado"),
        llm_api_key=os.getenv("LLM_API_KEY", "none"),
        redactor_backend=os.getenv("REDACTOR_BACKEND", "classifier"),
        query_translation=_bool("QUERY_TRANSLATION", True),
        chroma_host=os.getenv("CHROMA_HOST", "localhost"),
        chroma_port=int(os.getenv("CHROMA_PORT", "8000")),
        chroma_collection=os.getenv("CHROMA_COLLECTION", "corpus_infra"),
        rag_k=int(os.getenv("RAG_K", "4")),
        rag_max_distance=float(os.getenv("RAG_MAX_DISTANCE", "0.60")),
        traces_path=ROOT / os.getenv("TRACES_PATH", "traces/trazas.jsonl"),
    )
