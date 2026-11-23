"""Analizador por API: UNA llamada que devuelve tipo, consulta en inglés y parámetros de la herramienta.

Se usa solo cuando las reglas no deciden, o cuando se necesitan parámetros/traducción.
Incluye caché en archivo para no gastar cupo en preguntas repetidas.
"""
import json
import re
from pathlib import Path

from src.agent.prompts import PROMPT_ANALIZADOR
from src.agent.reglas import normalizar
from src.config import Settings
from src.llm.client import LLMError, chat

TIPOS = ("rag", "tool", "rag_tool", "direct")
_CACHE: dict[str, dict] | None = None


def extraer_json(texto: str) -> dict | None:
    """Toma el primer objeto JSON del texto (el modelo a veces añade ruido)."""
    inicio = texto.find("{")
    if inicio < 0:
        return None
    try:
        obj, _ = json.JSONDecoder().raw_decode(texto[inicio:])
    except json.JSONDecodeError:
        return None
    return obj if isinstance(obj, dict) else None


def validar_analisis(obj: dict | None) -> dict | None:
    if not obj or obj.get("tipo") not in TIPOS:
        return None
    herramienta = obj.get("herramienta")
    if herramienta is not None and not isinstance(herramienta, dict):
        herramienta = None
    consulta = obj.get("consulta_en")
    return {"tipo": obj["tipo"], "consulta_en": consulta.strip() if isinstance(consulta, str) else "",
            "herramienta": herramienta}


def _ruta_cache(s: Settings) -> Path:
    return s.traces_path.parent / "cache_analisis.jsonl"


def _cargar_cache(s: Settings) -> dict[str, dict]:
    global _CACHE
    if _CACHE is None:
        _CACHE = {}
        ruta = _ruta_cache(s)
        if ruta.exists():
            for linea in ruta.read_text(encoding="utf-8").splitlines():
                try:
                    reg = json.loads(linea)
                    _CACHE[reg["k"]] = reg["v"]
                except (json.JSONDecodeError, KeyError):
                    continue
    return _CACHE


def _guardar_cache(s: Settings, clave: str, valor: dict) -> None:
    _cargar_cache(s)[clave] = valor
    try:
        ruta = _ruta_cache(s)
        ruta.parent.mkdir(parents=True, exist_ok=True)
        with ruta.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"k": clave, "v": valor}, ensure_ascii=False) + "\n")
    except OSError:
        pass


def analizar(pregunta: str, tipo_sugerido: str | None, s: Settings) -> tuple[dict | None, str]:
    """Devuelve (analisis | None, estado). estado: 'cache' | 'api' | 'sin_llave' | 'error: ...'."""
    clave = f"{tipo_sugerido}|{normalizar(pregunta)}"
    cache = _cargar_cache(s)
    if clave in cache:
        return cache[clave], "cache"
    if not s.classifier_api_key or not s.classifier_base_url or not s.classifier_model:
        return None, "sin_llave"
    mensajes = [
        {"role": "system", "content": PROMPT_ANALIZADOR},
        {"role": "user", "content": f"Sugerencia de tipo (puede ser null): {tipo_sugerido}\nPregunta: {pregunta}"},
    ]
    extra = {"reasoning_effort": s.classifier_reasoning_effort} if s.classifier_reasoning_effort else None
    try:
        crudo = chat(s.classifier_base_url, s.classifier_api_key, s.classifier_model, mensajes,
                     temperature=0.0, max_tokens=800, extra=extra)
    except LLMError as e:
        return None, f"error: {e}"
    analisis = validar_analisis(extraer_json(crudo))
    if analisis is None:
        return None, "error: respuesta del analizador no es un JSON válido"
    _guardar_cache(s, clave, analisis)
    return analisis, "api"
