"""Quita de data/train.jsonl los ejemplos cuya pregunta aparece en docs/informe_fuga.md
con similitud semántica >= UMBRAL respecto a preguntas de evaluación/comparación.
Guarda copia de seguridad en data/train_antes_depurar.jsonl y lista lo retirado."""
import json, re, shutil, sys
from pathlib import Path

UMBRAL = float(sys.argv[1]) if len(sys.argv) > 1 else 0.92
informe = Path("docs/informe_fuga.md").read_text(encoding="utf-8").splitlines()

sim, maxsim = None, {}
for l in informe:
    m = re.match(r"- \[.*\] \(.*?, ([\d.]+)\)", l)
    if m:
        sim = float(m.group(1))
    elif "entrenamiento:" in l and sim is not None:
        q = l.split(": ", 1)[1].strip()
        maxsim[q] = max(maxsim.get(q, 0), sim)

quitar = {q for q, v in maxsim.items() if v >= UMBRAL}
ruta = Path("data/train.jsonl")
filas = [json.loads(x) for x in ruta.read_text(encoding="utf-8").splitlines() if x.strip()]
mantener = [f for f in filas if f.get("pregunta", "").strip() not in quitar]
retirados = len(filas) - len(mantener)

shutil.copy(ruta, "data/train_antes_depurar.jsonl")
ruta.write_text("\n".join(json.dumps(f, ensure_ascii=False) for f in mantener) + "\n", encoding="utf-8")
print(f"umbral {UMBRAL}: retirados {retirados} | quedan {len(mantener)} (mínimo del reto: 100)")
