#!/usr/bin/env bash
# Descarga los dos modelos GGUF que usa docker-compose (no se guardan en git por su tamaño).
#   models/modelo-ajustado.gguf : Qwen2.5-1.5B-Instruct + LoRA (este proyecto), Q4_K_M, ~0.92 GB
#   models/modelo-base.gguf     : Qwen2.5-1.5B-Instruct Q4_K_M sin ajustar, ~1.1 GB (solo para la comparación)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p models

AJUSTADO_URL="${AJUSTADO_URL:-https://github.com/daniel1321-estu/infraestructura/releases/download/v1.0/modelo-ajustado.gguf}"
BASE_URL="${BASE_URL:-https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf}"

bajar() {  # bajar <url> <destino>
  if [ -s "$2" ]; then echo "Ya existe $2"; return; fi
  echo "Descargando $2 ..."
  curl -fL --retry 3 -o "$2.tmp" "$1" && mv "$2.tmp" "$2"
}

bajar "$AJUSTADO_URL" models/modelo-ajustado.gguf
[ "${SOLO_AJUSTADO:-0}" = "1" ] || bajar "$BASE_URL" models/modelo-base.gguf
ls -lh models
