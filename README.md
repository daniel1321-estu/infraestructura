# Agente de IA para Infraestructura de TI (Ruta 1: fine-tuning)

Temas: modelo de responsabilidad compartida, SLA compuesto y disponibilidad, IAM y principio de menor privilegio.

## Puesta en marcha local
```bash
./scripts/setup.sh
source .venv/bin/activate
# edita .env con tus valores
pytest
python -m src.telegram_bot
```

## Estructura
Ver `docs/` y carpetas `src/`, `corpus/`, `data/`, `eval/`, `training/`.

## Separación entre entrenamiento y evaluación
(Por completar: procedimiento por facetas reservadas + verificación automática.)

## Despliegue
```bash
docker compose up -d --build
```
