"""Revisión manual (obligatoria) del borrador. Muestra cada ejemplo y tú decides.

Uso:  python -m scripts.revisar_dataset            (solo ejemplos pendientes)
Teclas:  a = aceptar   r = rechazar   s = saltar   q = salir (el progreso se guarda)
Aceptados -> data/train.jsonl (sin el campo 'validacion').  Decisiones -> data/revision.json
Si quieres EDITAR una respuesta, recházala, corrígela en data/train_borrador.jsonl y vuelve a pasar el script
con --reabrir <id>.
"""
import argparse
import json

from src.config import ROOT

BORRADOR = ROOT / "data" / "train_borrador.jsonl"
FINAL = ROOT / "data" / "train.jsonl"
DECISIONES = ROOT / "data" / "revision.json"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reabrir", nargs="*", default=[])
    args = ap.parse_args()
    reg = [json.loads(l) for l in BORRADOR.read_text(encoding="utf-8").splitlines() if l.strip()]
    dec = json.loads(DECISIONES.read_text(encoding="utf-8")) if DECISIONES.exists() else {}
    for i in args.reabrir:
        dec.pop(i, None)
    pendientes = [r for r in reg if r["id"] not in dec]
    print(f"{len(reg)} en borrador | {sum(v == 'a' for v in dec.values())} aceptados | "
          f"{sum(v == 'r' for v in dec.values())} rechazados | {len(pendientes)} pendientes\n")
    for n, r in enumerate(pendientes, start=1):
        print("=" * 100)
        print(f"[{n}/{len(pendientes)}] {r['id']} | {r['tipo']} | faceta: {r['faceta']}")
        print(f"Validación automática: {'OK' if r['validacion']['ok'] else r['validacion']['problemas']}")
        print(f"Docs recuperados: {', '.join(r['docs_recuperados'])}")
        print(f"\nPREGUNTA: {r['pregunta']}\n")
        print(r["messages"][2]["content"])
        while True:
            k = input("\n[a]ceptar / [r]echazar / [s]altar / [q]uitar: ").strip().lower()
            if k in ("a", "r", "s", "q"):
                break
        if k == "q":
            break
        if k != "s":
            dec[r["id"]] = k
            DECISIONES.write_text(json.dumps(dec, ensure_ascii=False, indent=1), encoding="utf-8")
    aceptados = [r for r in reg if dec.get(r["id"]) == "a"]
    with FINAL.open("w", encoding="utf-8") as fh:
        for r in aceptados:
            r = {k: v for k, v in r.items() if k not in ("validacion", "docs_recuperados")}
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\nGuardado: {len(aceptados)} ejemplos aceptados en {FINAL.name} (mínimo requerido: 100)")


if __name__ == "__main__":
    main()
