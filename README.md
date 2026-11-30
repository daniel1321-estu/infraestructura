# Agente de IA para Infraestructura de TI (Ruta 1: fine-tuning)

Agente de Telegram que responde sobre **modelo de responsabilidad compartida**, **SLA compuesto y disponibilidad** e
**IAM y principio de menor privilegio**. Combina RAG sobre un corpus de documentos oficiales, una herramienta propia
(calculadora de SLA compuesto), una lógica de decisión escrita por el estudiante y un modelo pequeño
(**Qwen2.5-1.5B-Instruct + LoRA**) que redacta la respuesta final con citas.

- Bot de Telegram: @DanielEstuCarvajal_infraBot (https://t.me/DanielEstuCarvajal_infraBot)
- Diagrama de arquitectura: `docs/arquitectura.png` (fuente editable `docs/arquitectura.mmd`)
- Diagrama del pipeline de entrenamiento: `docs/entrenamiento.png`

![Arquitectura](docs/arquitectura.png)

## 1. Qué hace cada modelo (y por qué)

| Modelo | Dónde corre | Para qué se usa | Quién escribe la respuesta final |
|---|---|---|---|
| `openai/gpt-oss-20b` | API de Groq | Analizador: confirma el tipo de pregunta, traduce la consulta a inglés para el RAG y extrae los parámetros del cálculo. También hace de juez automático al revisar el dataset. | No |
| `openai/gpt-oss-120b` | API de Groq | **Modelo profesor**: genera los ejemplos del dataset sobre el pipeline real. | No (solo en la fase de datos) |
| **Qwen2.5-1.5B-Instruct + LoRA** (GGUF Q4_K_M) | llama.cpp en el VPS | **Redactor final**: escribe la respuesta con el formato y las citas exigidos. | **Sí** |

En producción `REDACTOR_BACKEND=llm`, así que ninguna respuesta final sale de un modelo por API. El modo
`REDACTOR_BACKEND=classifier` existió solo durante el desarrollo, antes de tener el modelo ajustado.

El modelo base (1.5B, rango de 1B a 4B del reto) se eligió porque cabe y responde en un VPS de CPU, y porque el
adaptador LoRA es pequeño (18.4 M parámetros entrenables, 1.18 % del total).

## 2. Lógica de decisión (escrita por el estudiante)

Está en `src/agent/decidir.py` y `src/agent/reglas.py`. Orden de decisión:

1. **Reglas explícitas** (`reglas.py`), la primera que se cumple gana:
   - R1: el mensaje entero es un saludo → `direct`.
   - R2: hay porcentajes y señales de cálculo → `tool`; si además pide explicar (R2b) → `rag_tool`. Una pregunta
     definicional sin verbo de cálculo ("¿Qué es un SLA de 99.9%?") **no** entra aquí y sigue a R3.
   - R3: menciona un tema de la materia sin pedir cálculo → `rag`.
   - R4: nada de lo anterior → decide el analizador por API.
2. **Analizador por API** (una sola llamada, con caché): devuelve tipo, consulta en inglés y parámetros del cálculo.
3. **Tipo final:** gana la regla; si no hubo regla, el analizador; si todo falla, `rag`.
4. **Ramas:** `direct` (respuesta fija), `rag` (recuperar y redactar), `tool` (calcular y redactar), `rag_tool` (ambas).
5. **Salvaguardas:** sin fragmentos relevantes responde "No encontré información suficiente en el corpus"; si faltan
   datos del cálculo pide los porcentajes; un fallo del modelo devuelve un mensaje controlado. Todo queda en
   `traces/trazas.jsonl`.

## 3. Herramienta propia: calculadora de SLA (`src/tools/sla.py`)

Operaciones: `sla_compuesto` (serie A = ΠAᵢ, paralelo 1 − Π(1 − Aᵢ), expresiones anidadas en JSON), `downtime`
(minutos de caída por año, mes, semana o día) e `inversa` (disponibilidad lograda a partir de los minutos caídos).
Usa `Decimal`, valida los rangos (0–100 %), devuelve `{"ok": ...}` y un campo `metodo` que el redactor puede citar.

## 4. RAG

| Elemento | Valor |
|---|---|
| Corpus | 17 documentos oficiales (tabla abajo), 218 fragmentos |
| Fragmentación | 350 palabras con 50 de solape |
| Embeddings | `intfloat/multilingual-e5-base` (prefijos `query:` y `passage:`) |
| Base vectorial | Chroma 1.0.21 en Docker, distancia coseno |
| Recuperación | k = 4, distancia máxima 0.60 |
| Traducción de la consulta | La consulta se traduce a inglés antes de buscar |

**Evaluación de la recuperación** (`eval/eval_rag.py`, 18 preguntas con documento esperado): hit@4 = **17/18**
con la pregunta original y **18/18** con la consulta traducida. Por eso la traducción está activada.

### Corpus

| doc_id | Título | Entidad | URL | Acceso | Tema |
|---|---|---|---|---|---|
| `aws_shared_resp` | AWS Shared Responsibility Model | Amazon Web Services | https://aws.amazon.com/compliance/shared-responsibility-model/ | 2026-11-21 | responsabilidad_compartida |
| `azure_shared_resp` | Shared responsibility in the cloud | Microsoft Learn | https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility | 2026-11-21 | responsabilidad_compartida |
| `gcp_shared_fate` | Shared responsibility and shared fate on Google Cloud | Google Cloud | https://cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate | 2026-11-21 | responsabilidad_compartida |
| `nist_800_145` | The NIST Definition of Cloud Computing (SP 800-145) | NIST | https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf | 2026-11-21 | responsabilidad_compartida |
| `sre_embracing_risk` | Site Reliability Engineering - Cap. 3 Embracing Risk | Google | https://sre.google/sre-book/embracing-risk/ | 2026-11-21 | sla_disponibilidad |
| `sre_slo` | Site Reliability Engineering - Cap. 4 Service Level Objectives | Google | https://sre.google/sre-book/service-level-objectives/ | 2026-11-21 | sla_disponibilidad |
| `aws_reliability_availability` | AWS Well-Architected Reliability Pillar - Availability | Amazon Web Services | https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html | 2026-11-21 | sla_disponibilidad |
| `azure_composite_sla` | Azure Well-Architected - Reliability metrics (composite SLAs) | Microsoft Learn | https://learn.microsoft.com/en-us/azure/well-architected/reliability/metrics | 2026-11-21 | sla_disponibilidad |
| `aws_iam_best_practices` | Security best practices in IAM | Amazon Web Services | https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html | 2026-11-21 | iam_menor_privilegio |
| `aws_policy_eval` | Policy evaluation logic | Amazon Web Services | https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html | 2026-11-21 | iam_menor_privilegio |
| `azure_rbac_overview` | What is Azure role-based access control (Azure RBAC)? | Microsoft Learn | https://learn.microsoft.com/en-us/azure/role-based-access-control/overview | 2026-11-21 | iam_menor_privilegio |
| `azure_rbac_best` | Best practices for Azure RBAC | Microsoft Learn | https://learn.microsoft.com/en-us/azure/role-based-access-control/best-practices | 2026-11-21 | iam_menor_privilegio |
| `gcp_iam_overview` | IAM overview | Google Cloud | https://cloud.google.com/iam/docs/overview | 2026-11-21 | iam_menor_privilegio |
| `saltzer_schroeder` | The Protection of Information in Computer Systems | Saltzer & Schroeder (1975) | https://web.mit.edu/Saltzer/www/publications/protection/ | 2026-11-21 | iam_menor_privilegio |
| `aws_policy_eval_denyallow` | How AWS enforcement code logic evaluates requests to allow or deny access | Amazon Web Services | https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html | 2026-11-23 | iam_menor_privilegio |
| `aws_policy_eval_reqcontext` | Policy evaluation logic - Processing the request context | Amazon Web Services | https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-reqcontext.html | 2026-11-23 | iam_menor_privilegio |
| `saltzer_basic_principles` | The Protection of Information in Computer Systems - Basic Principles of Information Protection | Saltzer & Schroeder (1975) | https://web.mit.edu/Saltzer/www/publications/protection/Basic.html | 2026-11-23 | iam_menor_privilegio |

## 5. Dataset de fine-tuning

- **Generación:** el modelo profesor (`gpt-oss-120b`) responde sobre el pipeline real: mismos fragmentos recuperados,
  misma herramienta y el mismo `SYSTEM_PROMPT` (`src/agent/prompts.py`) que usan el entrenamiento y la comparación.
- **Validación estricta** (`src/agent/validar.py`): formato, citas `[Título, ubicación]` exactas, números iguales a los
  de la herramienta y detección de términos que no aparecen en los fragmentos.
- **Revisión:** juez automático + auditoría humana de una muestra de 25 ejemplos (`docs/muestra_auditoria.md`).
  Resultado de la auditoría (25 ejemplos, comparados uno por uno con su resultado de herramienta y sus fragmentos): **16 sin defectos, 3 correctos con reserva y 6 con defectos**.
  Los 6 defectos: en 3 ejemplos de cálculo el número de la herramienta es correcto pero el texto describe mal el método (serie en vez de paralelo, o una multiplicación que no da el resultado); 1 error de redacción («soluciones» por «solicitudes»); 1 detalle sin respaldo en los fragmentos; 1 negativa con puntos clave vacíos. Las 3 reservas son negativas fieles a los fragmentos pero sobre definiciones que sí están en el corpus (fallo de recuperación). Los 9 ejemplos están en `train.jsonl`: no se corrigieron antes de entrenar y es la causa probable de errores que se ven en las respuestas (por ejemplo, fórmulas mal descritas en T08).
- **Tamaño:** 164 borradores → 142 aceptados → **124 ejemplos finales** tras retirar los más parecidos a las
  preguntas de comparación (ver el apartado siguiente). Formato en `docs/formato_dataset.md`.

### Declaración de separación entre entrenamiento y evaluación

La separación se hizo por **facetas** (temas/subtemas), no por ejemplos sueltos. `data/facetas.csv` reserva 18 facetas
para entrenamiento, 9 para evaluación y 4 para la comparación; cada pregunta de evaluación o comparación pertenece
solo a facetas que no se usaron para generar ejemplos de entrenamiento.

Se comprobó automáticamente (`scripts/verificar_fuga.py`, informe en `docs/informe_fuga.md`) con tres criterios:
coincidencia exacta, similitud de Jaccard ≥ 0.6 y similitud de embeddings ≥ 0.88.

- No se encontraron coincidencias exactas ni casi exactas.
- La similitud semántica marcó 186 pares entre 88 preguntas de entrenamiento y las preguntas de comparación,
  todos entre 0.88 y 0.947. Son plantillas de cálculo de SLA con otros números (los embeddings casi no distinguen
  las cifras). Se retiraron los ejemplos con similitud ≥ 0.92 (`scripts/depurar_fuga.py`; copia en
  `data/train_antes_depurar.jsonl`) y el resto se declara como práctica de la misma habilidad con datos distintos.
- **Limitación:** las preguntas de cálculo de SLA de la comparación siguen siendo parecidas en estructura a ejemplos
  de entrenamiento. La comparación mide si el modelo respeta el formato, no si conoce los datos.

## 6. Entrenamiento (LoRA / QLoRA)

Notebook `training/entrenar_lora.ipynb`, ejecutado en Google Colab con GPU T4 y Unsloth.

| Parámetro | Valor |
|---|---|
| Modelo base | `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit` (1 562 179 072 parámetros) |
| Adaptador LoRA | r = 16, alpha = 16, dropout 0; q, k, v, o, gate, up, down (18 464 768 entrenables, 1.18 %) |
| Datos | 112 entrenamiento + 12 validación (semilla 3407) |
| Hiperparámetros | 3 épocas, lr 2e-4, lote 1 × acumulación 8 (Unsloth lo ajustó a 1 × 3 con *packing*), 45 pasos |
| Pérdida | solo sobre la respuesta del asistente (`train_on_responses_only`) |
| Duración | unos 4 minutos |
| Exportación | fusión y GGUF Q4_K_M (≈ 0.92 GB) |

| Época | Pérdida de entrenamiento | Pérdida de validación |
|---|---|---|
| 1 | 0.917 | 0.774 |
| 2 | 0.728 | 0.634 |
| 3 | 0.552 | 0.613 |

La validación casi se aplana en la época 3 mientras la de entrenamiento sigue bajando: hay un sobreajuste leve. Con
solo 12 ejemplos de validación esa cifra es ruidosa. Evidencias: `docs/evidencias/` (curva de pérdida,
`config_entrenamiento.json`, adaptador `adaptador_lora.zip` y capturas).


### Evidencias del entrenamiento (capturas)

**Configuración LoRA y parámetros entrenables** (18 464 768 de 1 562 179 072, 1.18 %):

![Configuración LoRA](docs/evidencias/01_config_lora_parametros.png)

**Preparación de datos** (112 entrenamiento / 12 validación; mediana 1160 tokens, máximo 1879, 0 excedidos de MAX_SEQ):

![Datos](docs/evidencias/02_datos_112_12.png)

**Entrenador** (pérdida solo sobre la respuesta; aviso de *packing*: 112 documentos → 44 filas):

![Entrenador](docs/evidencias/03_entrenador_packing.png)

**Pérdidas por época** (entrenamiento 0.917 → 0.728 → 0.552; validación 0.774 → 0.634 → 0.613):

![Pérdidas](docs/evidencias/04_entrenamiento_perdidas.png)

**Pruebas del modelo ajustado frente a la referencia del dataset:**

![Pruebas](docs/evidencias/05_pruebas_ajustado_vs_referencia.png)

**Guardado del adaptador y exportación a GGUF Q4_K_M:**

![Adaptador](docs/evidencias/06_guardar_adaptador.png)
![GGUF](docs/evidencias/07_exportacion_gguf.png)

**Modelos GGUF en disco** (ajustado 986 MB, base 1.12 GB) y prueba local del agente (saludo → `direct` por regla):

![Modelos](docs/evidencias/08_modelos_gguf_en_disco.png)
![Prueba local](docs/evidencias/09_prueba_local_saludo_direct.png)

## 7. Comparación modelo base vs. ajustado

Criterio declarado antes de medir en `docs/criterio_comparacion.md`: solo **forma** (formato, estructura, uso de la
herramienta y citación). Mismas 10 preguntas (`data/comparacion_10.csv`), mismo prompt, mismos fragmentos; solo cambia
el modelo (Qwen2.5-1.5B-Instruct Q4_K_M sin ajustar frente al ajustado). Script: `scripts/comparar_modelos.py`.

| Ejecución | Modelo | Total | Formato | Estructura | Herramienta | Citas | Validador estricto |
|---|---|---|---|---|---|---|---|
| PC local | base | 15/35 | 6/10 | 4/10 | 3/5 | 2/10 | 0/10 |
| PC local | **ajustado** | **30/35** | 10/10 | 9/10 | 4/5 | 7/10 | 8/10 |
| VPS | base | 18/35 | 7/10 | 5/10 | 3/5 | 3/10 | 0/10 |
| VPS | **ajustado** | **28/35** | 9/10 | 8/10 | 4/5 | 7/10 | 8/10 |

**Lectura.** En ambas ejecuciones el ajustado supera al base por 10 a 15 puntos, sobre todo en citas, formato y
estructura. Entre ejecuciones hay variación de ±2 a 3 puntos (temperatura 0.1), por eso se reportan las dos.

**Fallos del modelo ajustado** (los puntos perdidos): en c01 y c09 cita el documento sin la ubicación (`[Título]`
en vez de `[Título, ubicación]`); en c09 además omite citar la calculadora. En las pruebas de validación también
se vieron errores de contenido: una unidad equivocada ("al año" en vez de "al día"), una fórmula inventada
(`1−(1−99.985 %)²`) y LaTeX suelto. El ajuste enseña la forma; no garantiza que la explicación sea correcta.

**Caso c10 (AWS KMS, fuera del corpus).** El comportamiento correcto es negarse. El modelo base **inventó** "AWS KMS
usa AES-GCM" con una fuente que no lo dice y arrastró texto de las reglas; el ajustado respondió "No encontré
información suficiente en el corpus". La puntuación automática les dio lo mismo a ambos (0 en estructura y citas)
porque penaliza una negativa sin viñetas; la revisión manual muestra la diferencia real.

Respuestas completas lado a lado: `docs/comparacion_respuestas.md` y `docs/vps_comparacion_respuestas.md`.

## 8. Despliegue y latencia

**VPS:** AWS EC2 `m6i.xlarge` (4 vCPU, 16 GiB de RAM), Ubuntu 24.04 LTS, 40 GiB gp3, región us-east-1, solo CPU.
Cumple el mínimo del reto (4 vCPU, 8 GB). Servicios en Docker Compose: `chroma`, `llm` (llama.cpp con el GGUF
ajustado, `-c 4096 -t 4`) y `agent` (bot de Telegram). El servicio `llm_base` solo se levanta para la comparación.

| Medición | Resultado |
|---|---|
| Consulta por Telegram, rama `tool` (cálculo + redacción), en caliente | 8.8–8.9 s |
| Consulta por Telegram, rama `rag` | 13–25 s (primera tras arrancar: 21.5 s en la tanda final y hasta 32 s en otra) |
| Consulta por Telegram, rama `rag_tool` | 25–32 s |
| Saludo (respuesta fija) | < 1 s |
| Solo la redacción, 10 preguntas de la comparación (mediana / máx.), ajustado | 17.6 s / 28.3 s |
| Solo la redacción, 10 preguntas de la comparación (mediana / máx.), base | 25.9 s / 44.6 s |

La redacción de la comparación es más lenta que una consulta típica porque esas preguntas llevan más contexto y
respuestas más largas. El ajustado es más rápido que el base porque genera respuestas más cortas y ordenadas.

## 9. Trazas

`traces/trazas.jsonl` registra por conversación: pregunta, regla que decidió, tipo del analizador, tipo final y
fuente de la decisión, fragmentos con su distancia, argumentos de la herramienta, modelo redactor, si hay cita y la
latencia. El guion de las 14 conversaciones está en `docs/preguntas_trazas.md`.

**Decisión errónea y corrección (T11 → T12).** `¿Qué es un SLA de 99.9%?` se clasificaba como `tool` (regla R2: hay un
porcentaje y la palabra "SLA"), aunque es una pregunta conceptual. Se añadió `es_definicional` en `reglas.py` para
que las preguntas "¿Qué es…?" sin verbo de cálculo, serie, paralelo, downtime ni unidades de tiempo pasen a `rag`.
Se añadieron tres casos a `tests/test_reglas.py`.

**Antes de la corrección (T11, tres envíos, regla R2 → `tool`).** El bot no explica qué es un SLA y pide porcentajes
que el usuario nunca dio ("No se pudieron identificar los datos del cálculo"):

![T11 antes de la corrección](docs/evidencias/15_telegram_kms_T11_antes_mundial.png)
![T11 antes de la corrección (tercer envío)](docs/evidencias/16_telegram_T14_T11_antes.png)

**Después de la corrección (T12).** La misma pregunta ahora va a `rag` y responde con una explicación y dos citas del documento de Azure:

![T12 después de la corrección](docs/evidencias/17_telegram_T12_despues.png)

### Conversaciones de Telegram (evidencia de las trazas)

Saludo y consulta conceptual (IAM), con cita al documento:

![Saludo y menor privilegio](docs/evidencias/10_telegram_saludo_privilegio.png)
![Balanceador en serie, saludo y menor privilegio](docs/evidencias/11_telegram_balanceador_saludo_privilegio.png)

Responsabilidad compartida y presupuesto de error (RAG con varias citas):

![SaaS y presupuesto de error](docs/evidencias/12_telegram_saas_error_budget.png)

Cálculos con la herramienta (serie, downtime mensual, paralelo):

![Serie, minutos y paralelo](docs/evidencias/13_telegram_serie_minutos_paralelo.png)

Cálculo anidado con explicación (`rag_tool`) y cálculo inverso:

![rag_tool](docs/evidencias/14_telegram_rag_tool.png)

Pregunta fuera del corpus (AWS KMS → "No encontré información suficiente"), caso T11 y tema fuera de alcance:

![KMS, T11 y mundial](docs/evidencias/15_telegram_kms_T11_antes_mundial.png)

Cálculo sin datos (T14: sin porcentajes la regla de cálculo no se activa y responde `rag`):

![T14](docs/evidencias/16_telegram_T14_T11_antes.png)

**Observaciones de calidad sobre estas respuestas** (el modelo de 1.5B no es perfecto):
- Los resultados numéricos de la herramienta salen bien (99.840 %, 99.9975 %, 99.9875 %), pero el texto alrededor a veces
  se equivoca: en T06 llama "mensual" a 5.04 min (que es el valor semanal), en T08 la fórmula de los puntos clave
  multiplica 99.99 × 99.5 × 99.5 en vez de usar la fórmula en paralelo, y en T09 redondea 99.93 % a 99.9 %.
- La respuesta de menor privilegio cita bien la fuente, pero repite ejemplos del documento (bancos, armas nucleares)
  que no ayudan a un usuario de infraestructura de TI.
- Las citas aparecen como `[Título, ubicación]` en casi todas; en una de las capturas sale con el formato `[1] (...)`.


## 10. Limitaciones

- El modelo de 1.5B comete errores de unidades y fórmulas y a veces omite la ubicación en las citas.
- La comparación mide forma con 10 preguntas y una sola ejecución por entorno; la diferencia es consistente pero
  tiene ruido, y parte de la ventaja del ajustado es que conoce la plantilla.
- El analizador depende de una API externa (Groq); si cae, las reglas siguen funcionando y el redactor sigue local.
- Los GGUF del base (cuantizado por Qwen) y del ajustado (cuantizado por Unsloth) no son byte a byte equivalentes.
- El umbral de distancia del RAG (0.60) no está calibrado de forma fina; se fijó de forma conservadora.
- Las latencias son de CPU; una GPU las reduciría mucho.

## 11. Cómo ejecutarlo

> **Para el revisor:** la guía de despliegue paso a paso (clonar, modelos, Docker Compose) y el mapa de dónde está cada parte está en [`REVISION.md`](REVISION.md).

### Local (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env        # completa TELEGRAM_BOT_TOKEN y CLASSIFIER_API_KEY
docker run -d --name chroma -p 8000:8000 chromadb/chroma:1.0.21
python -m src.rag.ingest
python -m src.telegram_bot
pytest
```

### Servidor (Docker Compose)

```bash
docker compose up -d chroma llm
docker compose run --rm agent python -m src.rag.ingest
docker compose up -d --build agent
# comparación base vs. ajustado
docker compose --profile comparacion up -d llm_base
docker compose run --rm agent python -m scripts.comparar_modelos \
  --ajustado http://llm:8080/v1 --base http://llm_base:8080/v1 --salida docs/vps_comparacion
```

Los modelos `.gguf` no se suben al repositorio (`models/` está en `.gitignore`). Se descargan con `bash deploy/descargar_modelos.sh` (ajustado desde el Release `v1.0` del repositorio y base desde Hugging Face) y quedan en `models/modelo-ajustado.gguf` y `models/modelo-base.gguf`.

## 12. Estructura del repositorio

```
src/agent/    reglas.py, analizador.py, decidir.py, prompts.py, validar.py
src/tools/    sla.py (calculadora de SLA)
src/rag/      loaders, chunking, embeddings, store, ingest, retrieve
src/          telegram_bot.py, config.py, llm/client.py
corpus/       fuentes.csv, raw/ (originales), texto/
data/         facetas.csv, train.jsonl, comparacion_10.csv, eval_rag.csv
eval/         eval_rag.py (hit@k)
scripts/      generar_dataset, auto_revisar, verificar_fuga, depurar_fuga, comparar_modelos
training/     entrenar_lora.ipynb
docs/         arquitectura.png, criterio_comparacion.md, preguntas_trazas.md, informe_fuga.md, evidencias/
tests/        pruebas (84)
```
