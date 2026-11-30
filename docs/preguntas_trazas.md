# Guion para las trazas de Telegram (≥ 10 conversaciones)

Escribe cada mensaje tal cual al bot. Anota o captura la respuesta. Las trazas se guardan solas en
`traces/trazas.jsonl` (tipo de decisión, fuente de la decisión, fragmentos, modelo, latencia, citas).

| # | Mensaje | Rama esperada | Qué demuestra |
|---|---|---|---|
| T01 | `Hola` | direct (R1) | Respuesta fija sin RAG ni modelo |
| T02 | `¿Qué es el principio de menor privilegio?` | rag | Recuperación + redacción con citas |
| T03 | `¿Qué responsabilidades tiene el cliente en un servicio SaaS según el modelo de responsabilidad compartida?` | rag | Tema de responsabilidad compartida |
| T04 | `¿Para qué sirve el presupuesto de error?` | rag | Tema de SLA / SRE |
| T05 | `Tengo tres servicios en serie con 99.9%, 99.95% y 99.99%. ¿Qué disponibilidad total tienen?` | tool | Herramienta en serie |
| T06 | `¿Cuántos minutos al mes puede estar caído un servicio con 99.95%?` | tool | Herramienta: downtime |
| T07 | `Dos nodos de 99.5% en paralelo, ¿qué disponibilidad dan?` | tool | Herramienta en paralelo |
| T08 | `Calcula la disponibilidad de un balanceador de 99.99% en serie con dos servidores de 99.5% en paralelo y explica por qué la redundancia ayuda.` | rag_tool | Expresión anidada + explicación |
| T09 | `Tuve 30 minutos de caída en un mes: ¿qué disponibilidad logré y qué significa para mi SLO de 99.9%?` | rag_tool | Cálculo inverso + explicación |
| T10 | `¿Qué algoritmo usa AWS KMS para cifrar las llaves de datos?` | rag (sin información) | Negativa correcta: el corpus no cubre KMS |
| T11 | `¿Qué es un SLA de 99.9%?` | **tool (decisión errónea)** | Se pregunta ANTES de aplicar la corrección |
| T12 | `¿Qué es un SLA de 99.9%?` | rag (corregida) | La misma pregunta DESPUÉS de la corrección |
| T13 | `¿Quién ganó el mundial?` | direct (fuera de tema) | Rechazo de temas fuera de alcance |
| T14 | `Calcula la disponibilidad de dos servicios en serie` | rag (sin porcentajes la regla de cálculo no se activa) | Explicación citada de la fórmula en vez de pedir datos |

## Cómo producir el caso T11 → T12 (decisión errónea y su corrección)

1. **Antes de actualizar el código**, envía T11 al bot. La regla R2 ve un porcentaje y la palabra "SLA" y la manda a
   la herramienta de cálculo, aunque la pregunta es conceptual. Anota qué respondió (número de downtime en vez de
   una explicación, o un mensaje de datos incompletos) y guarda la captura.
2. Aplica la corrección (`src/agent/reglas.py`: función `es_definicional`), que manda las preguntas definicionales
   ("¿Qué es...?") sin verbo de cálculo a `rag`. Las pruebas pasan de 81 a 84.
3. Reconstruye y reinicia el agente en el servidor:
   ```bash
   docker compose build agent && docker compose up -d agent
   ```
4. Envía T12 (la misma pregunta). Ahora debe responder con una explicación citada. Guarda la captura.

## Recoger las trazas

```bash
tail -n 30 traces/trazas.jsonl            # en el servidor, para revisarlas
```
```powershell
scp -i $HOME\.ssh\agente-key.pem ubuntu@IP:~/agente/traces/trazas.jsonl traces\
```
