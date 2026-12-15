
import pytest
from eco_pay import procesar_pago

def test_verificacion_parametros():
    res = procesar_pago(100.0, "CTA-001-TEST", "CODIGO_ECO2026")
    assert res["cuenta"] == "CTA-001-TEST"

def test_verificacion_codigo_vacio():
    with pytest.raises(ValueError):
        procesar_pago(50.0, "CTA-001", "")

@pytest.mark.parametrize("cuenta", ["", None, 12345])
def test_verificacion_cuenta_invalida(cuenta):
    with pytest.raises(ValueError):
        procesar_pago(50.0, cuenta, "CODIGO_ECO2026")

@pytest.mark.parametrize("monto", ["100", None, True])
def test_verificacion_monto_no_numerico(monto):
    with pytest.raises(ValueError):
        procesar_pago(monto, "CTA-001", "CODIGO_ECO2026")
