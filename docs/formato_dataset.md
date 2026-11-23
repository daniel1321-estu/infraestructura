# Formato del dataset de entrenamiento (data/train.jsonl)

Una línea JSON por ejemplo:

```json
{"id": "tr-001", "faceta": "definicion_menor_privilegio", "tipo": "rag", "pregunta": "...",
 "messages": [
   {"role": "system", "content": "<SYSTEM_PROMPT de src/agent/prompts.py, idéntico>"},
   {"role": "user", "content": "<salida de construir_prompt_usuario(...)>"},
   {"role": "assistant", "content": "Respuesta: ...\nPuntos clave:\n- ...\nFuentes:\n- [Documento, ubicación]"}
 ]}
```

Reglas:
- El `system` y el `user` se generan con las MISMAS funciones del agente (src/agent/prompts.py). Si cambias el prompt, regenera todo.
- Las facetas deben ser solo las marcadas `entrenamiento` en data/facetas.csv.
- Mezcla sugerida (≥150): ~60 rag, ~40 tool, ~25 rag_tool, ~15 "sin información suficiente", ~10 errores de validación.
- Revisa a mano cada ejemplo: una respuesta con un dato falso entrena al modelo a inventar.

# Composición sugerida de las 10 preguntas de comparación
4 rag, 3 tool, 2 rag_tool y 1 sin información en el corpus; todas de facetas `comparacion`.
