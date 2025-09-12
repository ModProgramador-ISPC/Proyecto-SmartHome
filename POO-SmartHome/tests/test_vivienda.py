import pytest
from clases.vivienda import Vivienda

def test_crear_vivienda_basica():
    v = Vivienda("Casa Centro")
    assert v.id is None
    assert v.nombre == "Casa Centro"
    assert v.habitaciones == []
    assert v.dispositivos == []

@pytest.mark.parametrize("nombre_incorrecto", [123,"", "   ", None])
def test_nombre_invalido(nombre_incorrecto):
    with pytest.raises(ValueError):
        Vivienda(nombre_incorrecto)

@pytest.mark.parametrize("id_invalido", [0, -1, "1"])
def test_id_invalido(id_invalido):
    with pytest.raises(ValueError):
        Vivienda("Casa Centro", id=id_invalido)

