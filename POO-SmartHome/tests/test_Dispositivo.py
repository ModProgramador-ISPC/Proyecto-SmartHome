import pytest
from dominio.dispositivo import Dispositivo

cafetera = Dispositivo ("cafetera", "hitachi", "slim", True, 1, 2)

def test_constructor():
    assert cafetera.nombre == "cafetera"
    assert cafetera.marca == "hitachi"
    assert cafetera.modelo == "slim"
    assert cafetera.estado == True
    assert cafetera.id_tipo == 1
    assert cafetera.id_habitacion == 2

def test_encender():
    tele = Dispositivo ("tele", "samsumg", "plano", False, 1)
    tele.encender()
    assert tele.estado == True

def test_apagar():
    tele = Dispositivo ("tele", "samsumg", "plano", True, 1)
    tele.apagar()
    assert tele.estado == False

def test_error_si_nombre_vacio():
    with pytest.raises(ValueError, match="nombre"):
        Dispositivo("", "Samsung", "plano", False, 1)