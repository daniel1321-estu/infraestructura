"""Trazas: una línea JSON por consulta con la decisión del agente."""
import json
import time
from pathlib import Path


def log_trace(path: Path, **campos) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    registro = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), **campos}
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False) + "\n")
