import pytest

from src.rag.chunking import fragmentar
from src.rag.loaders import dividir_por_encabezados


def test_fragmentar_corto_un_solo_trozo():
    assert len(fragmentar("a b c", 10, 2)) == 1


def test_fragmentar_solapa():
    texto = " ".join(str(i) for i in range(100))
    trozos = fragmentar(texto, 40, 10)
    assert trozos[0].split()[-10:] == trozos[1].split()[:10]
    assert " ".join(trozos).count("99") >= 1


def test_fragmentar_vacio_y_parametros_invalidos():
    assert fragmentar("   ") == []
    with pytest.raises(ValueError):
        fragmentar("a b c", 5, 5)


def test_dividir_por_encabezados():
    md = "intro\n# Uno\ntexto uno\n## Dos\ntexto dos"
    assert dividir_por_encabezados(md) == [("Introducción", "intro"), ("Uno", "texto uno"), ("Dos", "texto dos")]
