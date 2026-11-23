"""Cliente mínimo para APIs compatibles con OpenAI (/chat/completions).

Sirve tanto para el clasificador por API (Groq) como para el modelo ajustado
servido con llama.cpp u Ollama.
"""
import time

import httpx


class LLMError(RuntimeError):
    """Fallo al llamar al modelo (red, límite de uso, respuesta inválida)."""


def _espera(resp: httpx.Response | None, intento: int) -> float:
    if resp is not None:
        try:
            return min(float(resp.headers.get("retry-after", "")), 30.0)
        except ValueError:
            pass
    return float(min(2 ** (intento + 1), 20))


def chat(base_url: str, api_key: str, model: str, messages: list[dict], *,
         temperature: float = 0.0, max_tokens: int = 600, timeout: float = 120.0,
         reintentos: int = 3, extra: dict | None = None) -> str:
    url = base_url.rstrip("/") + "/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    body = {"model": model, "messages": messages, "temperature": temperature,
            "max_tokens": max_tokens, **(extra or {})}
    ultimo_error = "sin intentos"
    for intento in range(reintentos):
        resp = None
        try:
            resp = httpx.post(url, json=body, headers=headers, timeout=timeout)
            if resp.status_code == 400 and "reasoning_effort" in body and "reasoning" in resp.text.lower():
                body.pop("reasoning_effort")          # el modelo no admite ese parámetro
                continue
            if resp.status_code in (429, 500, 502, 503, 504):
                ultimo_error = f"HTTP {resp.status_code}"
                time.sleep(_espera(resp, intento))
                continue
            resp.raise_for_status()
            contenido = resp.json()["choices"][0]["message"].get("content")
            return (contenido or "").strip()
        except (httpx.TimeoutException, httpx.TransportError) as e:
            ultimo_error = f"red: {type(e).__name__}"
            time.sleep(_espera(None, intento))
        except (httpx.HTTPStatusError, KeyError, IndexError, ValueError) as e:
            raise LLMError(f"Respuesta inválida del modelo: {type(e).__name__}: {e}") from e
    raise LLMError(f"No se obtuvo respuesta tras {reintentos} intentos ({ultimo_error}).")
