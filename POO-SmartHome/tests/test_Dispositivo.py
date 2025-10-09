import pytest
from dominio.dispositivo import Dispositivo

cafetera = Dispositivo ("cafetera", "hitachi", "slim", True, "electrodomestico")

def test_constructor():
    assert cafetera.nombre == "cafetera"
    assert cafetera.marca == "hitachi"
    assert cafetera.modelo == "slim"
    assert cafetera.estado == True
    assert cafetera.tipo == "electrodomestico"

def test_encender():
    tele = Dispositivo ("tele", "samsumg", "plano", False, "Electrodomestico")
    tele.encender()
    assert tele.estado == True

def test_apagar():
    tele = Dispositivo ("tele", "samsumg", "plano", True, "Electrodomestico")
    tele.apagar()
    assert tele.estado == False

def test_error_si_nombre_vacio():
    with pytest.raises(ValueError, match="nombre"):
        Dispositivo("", "Samsung", "plano", False, "Electrodomestico")