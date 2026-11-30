# Guía para el revisor: desplegar y revisar el proyecto

## Qué necesita para desplegarlo

**Servidor**
- Linux (probado en Ubuntu 24.04) con Docker y Docker Compose v2.
- Mínimo 4 vCPU y 8 GB de RAM (probado en AWS m6i.xlarge: 4 vCPU, 16 GiB), 40 GB de disco libre. Solo CPU, no hace falta GPU.
- Salida a internet: GitHub (modelo ajustado), Hugging Face (modelo base y modelo de embeddings), Groq (analizador) y Telegram.
- Ningún puerto de entrada es necesario: el bot usa *long polling*.

**Credenciales** (van en el archivo `.env`, que no está en el repositorio y nunca debe subirse)

| Variable | Qué es | De dónde sale |
|---|---|---|
| `TELEGRAM_BOT_TOKEN` | Token del bot de Telegram | Se entrega por mensaje privado (bot `@DanielEstuCarvajal_infraBot`) o se crea uno propio con @BotFather |
| `CLASSIFIER_API_KEY` | Clave de la API de Groq para el analizador `openai/gpt-oss-20b` | Cuenta gratuita en https://console.groq.com |

Un mismo token solo puede ser usado por **un** servidor a la vez. Si el autor tiene su propio servidor encendido con ese token, el bot responderá de forma errática (error 409 de Telegram); el autor lo mantiene apagado durante la revisión. Al terminar, el token puede revocarse desde @BotFather.

El resto de variables ya tiene valores por defecto en `.env.example` y en `docker-compose.yml` (el redactor usa el modelo local ajustado, no una API).

**Tiempos esperados:** la primera indexación descarga el modelo de embeddings (~1 GB) y tarda unos minutos; la primera pregunta al bot tras arrancar tarda hasta ~30 s por la carga en frío del modelo; una consulta con herramienta tarda unos 9 s, con RAG de 13 a 25 s y con RAG más cálculo de 25 a 32 s (CPU).

## Pasos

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

## Si algo falla

| Síntoma | Qué mirar |
|---|---|
| El bot no responde | `docker compose ps` (los tres servicios en `Up`) y `docker compose logs --tail 30 agent` |
| Error 409 / respuestas intermitentes | Otro servidor está usando el mismo token de Telegram |
| `llm` no arranca | Falta `models/modelo-ajustado.gguf`: repetir `bash deploy/descargar_modelos.sh` |
| «No encontré información suficiente» a todo | No se indexó el corpus: repetir el paso de `src.rag.ingest` |
| Error de la API del analizador | Revisar `CLASSIFIER_API_KEY` y los límites de la cuenta de Groq |
| Para ver las decisiones en vivo | `tail -f traces/trazas.jsonl` |
