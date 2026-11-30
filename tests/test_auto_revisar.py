from scripts.auto_revisar import decidir, parsear_veredicto


def test_parsear_veredicto():
    assert parsear_veredicto('ok {"fiel": true, "no_respaldado": []}') == {"fiel": True, "no_respaldado": []}
    assert parsear_veredicto('{"fiel": false, "no_respaldado": ["EC2"]}')["no_respaldado"] == ["EC2"]
    assert parsear_veredicto("sin json") is None
    assert parsear_veredicto('{"fiel": "si"}') is None


def test_decidir():
    assert decidir(False, {"fiel": True, "no_respaldado": []}, True)[0] == "r"
    assert decidir(True, {"fiel": True, "no_respaldado": []}, True)[0] == "a"
    d, m = decidir(True, {"fiel": False, "no_respaldado": ["IAM"]}, True)
    assert d == "r" and "IAM" in m
    assert decidir(True, None, True)[0] == "r"
    assert decidir(True, None, False)[0] == "a"
