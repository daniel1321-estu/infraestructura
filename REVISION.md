# Guía para el revisor: desplegar y revisar el proyecto

Requisitos: un servidor Linux con Docker y Docker Compose, 4 vCPU y 8 GB de RAM como mínimo, y salida a internet.

```bash
git clone https://github.com/daniel1321-estu/infraestructura.git agente && cd agente
cp .env.example .env          # completar TELEGRAM_BOT_TOKEN y CLASSIFIER_API_KEY (Groq)
bash deploy/descargar_modelos.sh   # SOLO_AJUSTADO=1 para omitir el modelo base
docker compose up -d chroma llm
docker compose run --rm agent python -m src.rag.ingest   # indexa el corpus (218 fragmentos)
docker compose up -d --build agent
docker compose ps
```

Comprobación: escribir `Hola` y luego `¿Qué es el principio de menor privilegio?` al bot de Telegram.
La primera consulta tras arrancar tarda más por la carga en frío del modelo.

## Dónde revisar cada parte

| Qué | Dónde |
|---|---|
| Documentos del corpus (originales y texto extraído) | `corpus/raw/`, `corpus/texto/`, `corpus/fuentes.csv` |
| Dataset de entrenamiento y evaluación | `data/train.jsonl`, `data/facetas.csv`, `data/comparacion_10.csv` |
| Cómo se generó y validó el dataset | `scripts/`, `docs/informe_fuga.md`, `docs/muestra_auditoria.md` |
| Entrenamiento LoRA | `training/entrenar_lora.ipynb`, `docs/evidencias/` |
| Comparación base vs. ajustado | `docs/criterio_comparacion.md`, `docs/comparacion_*`, `docs/vps_comparacion_*` |
| Trazas de Telegram | `traces/trazas_entrega.jsonl`, `docs/preguntas_trazas.md` |
| Arquitectura | `README.md`, `docs/arquitectura.png` |
