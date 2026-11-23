import math

import pytest

from src.tools.sla import (ErrorValidacion, disponibilidad_desde_downtime, downtime,
                           ejecutar_herramienta, sla_compuesto)


def test_serie_tres_servicios():
    r = sla_compuesto({"serie": [99.9, 99.9, 99.9]})
    assert math.isclose(r["disponibilidad_pct"], 99.7002999, rel_tol=1e-9)


def test_paralelo_dos_servicios():
    assert math.isclose(sla_compuesto({"paralelo": [99.9, 99.9]})["disponibilidad_pct"], 99.9999, rel_tol=1e-12)


def test_combinado():
    r = sla_compuesto({"serie": [99.99, {"paralelo": [99.9, 99.9]}, 99.95]})
    assert math.isclose(r["disponibilidad_pct"], 100 * 0.9999 * 0.999999 * 0.9995, rel_tol=1e-9)


def test_componente_unico():
    assert sla_compuesto(99.5)["disponibilidad_pct"] == 99.5
    assert sla_compuesto({"serie": [99.5]})["disponibilidad_pct"] == 99.5


def test_extremos():
    assert sla_compuesto({"serie": [100, 100]})["disponibilidad_pct"] == 100
    assert sla_compuesto({"paralelo": [0, 0]})["disponibilidad_pct"] == 0
    assert math.isclose(sla_compuesto({"paralelo": [0, 99]})["disponibilidad_pct"], 99)
    assert sla_compuesto({"serie": [0, 99]})["disponibilidad_pct"] == 0
    assert sla_compuesto(100)["downtime_minutos"]["anio"] == 0


def test_downtime_99_9_anio():
    assert math.isclose(downtime(99.9)["downtime_minutos"]["anio"], 525.6, rel_tol=1e-9)
    assert math.isclose(downtime(99.99)["downtime_minutos"]["mes"], 4.38, rel_tol=1e-9)


def test_inversa():
    r = disponibilidad_desde_downtime(5, "mes")
    assert math.isclose(r["disponibilidad_pct"], 100 * (1 - 5 / 43800), rel_tol=1e-9)
    assert disponibilidad_desde_downtime(0, "anio")["disponibilidad_pct"] == 100


@pytest.mark.parametrize("malo", [-1, 100.01, "99", None, True, float("nan"), float("inf"), [], {}, {"serie": []},
                                  {"otro": [99]}, {"serie": [99], "paralelo": [99]}, {"serie": 99}])
def test_entradas_invalidas(malo):
    with pytest.raises(ErrorValidacion):
        sla_compuesto(malo)


def test_profundidad_y_tamano():
    expr = 99.0
    for _ in range(10):
        expr = {"serie": [expr]}
    with pytest.raises(ErrorValidacion):
        sla_compuesto(expr)
    with pytest.raises(ErrorValidacion):
        sla_compuesto({"serie": [99.0] * 51})


def test_inversa_invalida():
    for args in [(-1, "mes"), (10**9, "mes"), (5, "siglo"), ("5", "mes"), (True, "mes")]:
        with pytest.raises(ErrorValidacion):
            disponibilidad_desde_downtime(*args)


def test_ejecutar_herramienta_no_lanza():
    assert ejecutar_herramienta({"operacion": "sla_compuesto", "expresion": {"serie": [99.9, 99.9]}})["ok"]
    assert ejecutar_herramienta({"operacion": "downtime", "disponibilidad": 99.9})["ok"]
    assert ejecutar_herramienta({"operacion": "inversa", "minutos": 5, "periodo": "mes"})["ok"]
    for malo in [None, "x", {}, {"operacion": "zzz"}, {"operacion": "downtime", "disponibilidad": 120}]:
        r = ejecutar_herramienta(malo)
        assert r["ok"] is False and r["error"]


def test_formato_nueves():
    assert sla_compuesto(99.999)["disponibilidad_texto"].startswith("99.999")
