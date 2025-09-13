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

#Pruebas para Habitacion
class HabitacionPrueba:
    def __init__(self, id, nombre):
        self.id = id
        self.nombre = nombre

def test_agregar_habitacion_valida():
    v = Vivienda("Casa centro")
    h = HabitacionPrueba(1, "cocina")
    v.agregar_habitacion(h)
    assert len(v.habitaciones) == 1
    assert v.habitaciones[0].nombre == "cocina"

def test_eliminar_habitacion_por_id():
    v = Vivienda("Casa centro")
    h1 = HabitacionPrueba(1, "cocina")
    h2 = HabitacionPrueba(2, "dormitorio")
    v.agregar_habitacion(h1)
    v.agregar_habitacion(h2)

    v.eliminar_habitacion(1)

    assert len(v.habitaciones) == 1
    assert v.habitaciones[0].id == 2
    
