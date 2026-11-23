"""Prueba rápida sin Telegram:  python -m src.agent.run "tu pregunta" """
import sys

from src.agent.decidir import responder

if __name__ == "__main__":
    pregunta = " ".join(sys.argv[1:]) or "¿Qué es el principio de menor privilegio?"
    r = responder(pregunta)
    print(f"[{r['tipo']}] decidido por: {r['fuente_decision']}\n")
    print(r["respuesta"])
