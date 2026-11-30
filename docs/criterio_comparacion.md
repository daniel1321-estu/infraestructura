# Criterio de comparación (declarado ANTES de medir)

Fecha de redacción: 30 de noviembre de 2026 (fecha en que se dejó formalizado por escrito; el criterio se aplicó sin cambios en las mediciones)

Se mide únicamente **forma**, no conocimiento factual. Cada criterio vale 0 o 1 por pregunta y se calcula con
`scripts/comparar_modelos.py`:

| Criterio | Se cumple (1) cuando... |
|---|---|
| 1. Formato | La respuesta empieza por `Respuesta:` y contiene `Puntos clave:` y `Fuentes:`. |
| 2. Estructura | Cumple el formato, tiene al menos 2 viñetas en puntos clave, al menos 1 en fuentes y no pasa de 1800 caracteres. |
| 3. Uso de la herramienta (solo si aplica) | Cita `[Herramienta: calculadora de SLA]` y usa los números que devolvió la herramienta. |
| 4. Citación de fuentes | Hay citas, todas existen entre los fragmentos recuperados con el formato `[Título, ubicación]` exacto (o son la herramienta) y al menos una es un fragmento cuando se recuperaron fragmentos. |

Máximo por pregunta: 4 puntos (3 si no aplica la herramienta). Total posible sobre las 10 preguntas: 35.

Condiciones: las mismas 10 preguntas (`data/comparacion_10.csv`), el mismo prompt de sistema, los mismos fragmentos
y el mismo resultado de herramienta; solo cambia el modelo. Temperatura 0.1, máximo 500 tokens.

Limitación declarada: el criterio de citas y estructura penaliza una negativa correcta ("No encontré información
suficiente") porque no tiene viñetas ni citas. Ocurre en c10; se comenta aparte en el README.
