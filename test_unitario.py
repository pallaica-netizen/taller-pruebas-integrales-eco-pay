
import pytest
from eco_pay import procesar_pago

CODIGO_VALIDO = "CODIGO_ECO2026"

def test_pago_exitoso():
    res = procesar_pago(150.0, "CTA-001", CODIGO_VALIDO)
    assert res["estado"] == "APROBADO"
    assert res["monto"] == 150.0

def test_pago_monto_invalido():
    with pytest.raises(ValueError):
        procesar_pago(-50.0, "CTA-001", CODIGO_VALIDO)

@pytest.mark.parametrize("monto", [0, 10001])
def test_monto_fuera_de_rango(monto):
    with pytest.raises(ValueError):
        procesar_pago(monto, "CTA-001", CODIGO_VALIDO)

def test_codigo_incorrecto():
    with pytest.raises(ValueError):
        procesar_pago(50.0, "CTA-001", "CODIGO_FALSO")
