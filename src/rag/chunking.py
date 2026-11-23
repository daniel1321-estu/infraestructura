"""Fragmentación por palabras con solapamiento (≈ 1 palabra ~ 1.3-1.5 tokens)."""


def fragmentar(texto: str, max_palabras: int = 350, solape: int = 50) -> list[str]:
    if max_palabras <= solape:
        raise ValueError("max_palabras debe ser mayor que solape")
    palabras = texto.split()
    if not palabras:
        return []
    paso = max_palabras - solape
    fragmentos = []
    for inicio in range(0, len(palabras), paso):
        trozo = palabras[inicio : inicio + max_palabras]
        fragmentos.append(" ".join(trozo))
        if inicio + max_palabras >= len(palabras):
            break
    return fragmentos
