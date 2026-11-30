"""Vuelve a aplicar el validador actual al borrador YA generado (no llama a ninguna API).

Uso:  python -m scripts.revalidar_borrador
Reconstruye fragmentos y resultado de la herramienta a partir del prompt guardado en cada ejemplo.
"""
import csv
import json
import re

from src.agent.validar import validar_respuesta
from src.config import ROOT

BORRADOR = ROOT / "data" / "train_borrador.jsonl"
FUENTES = ROOT / "corpus" / "fuentes.csv"


def parsear_fragmentos(user: str, titulos: list[str]) -> list[dict]:
    frs = []
    for linea in user.splitlines():
        m = re.match(r"^\[(\d+)\] \((.*)$", linea)
        if not m:
            continue
        resto = m.group(2)
        for t in sorted(titulos, key=len, reverse=True):
            if resto.startswith(t + ", "):
                cola = resto[len(t) + 2:]
                i = cola.find(") ")
                # la ubicación termina en el primer ") " (la sección puede contener paréntesis; se toma la más corta válida)
                ubic, texto = (cola[:i], cola[i + 2:]) if i >= 0 else (cola.rstrip(")"), "")
                frs.append({"titulo": t, "ubicacion": ubic, "texto": texto})
                break
    return frs


def parsear_resultado(user: str):
    for linea in user.splitlines():
        if linea.startswith("RESULTADO_HERRAMIENTA: "):
            return json.loads(linea[len("RESULTADO_HERRAMIENTA: "):])
    return None


def main() -> None:
    titulos = [f["titulo"] for f in csv.DictReader(FUENTES.open(encoding="utf-8", newline=""))]
    reg = [json.loads(l) for l in BORRADOR.read_text(encoding="utf-8").splitlines() if l.strip()]
    antes = sum(r["validacion"]["ok"] for r in reg)
    for r in reg:
        user = r["messages"][1]["content"]
        frs = parsear_fragmentos(user, titulos)
        problemas = validar_respuesta(r["messages"][2]["content"], r["tipo"], frs or None,
                                      parsear_resultado(user), r["pregunta"])
        r["validacion"] = {"ok": not problemas, "problemas": problemas}
    with BORRADOR.open("w", encoding="utf-8") as fh:
        for r in reg:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    despues = sum(r["validacion"]["ok"] for r in reg)
    print(f"Válidos antes: {antes}/{len(reg)} | ahora: {despues}/{len(reg)}")
    for r in reg:
        if not r["validacion"]["ok"]:
            p = " | ".join(r["validacion"]["problemas"])
            print(f"{r['id']} [{r['tipo']}] {p[:160]}")


if __name__ == "__main__":
    main()
