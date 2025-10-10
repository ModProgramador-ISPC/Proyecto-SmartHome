import pytest
from dominio.vivienda import Vivienda

def test_crear_vivienda_basica():
    v = Vivienda("Casa Centro")
    assert v.id is None
    assert v.nombre == "Casa Centro"
    assert v.habitaciones == []
    assert v.usuarios == []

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

#Pruebas para Usuario
class UsuarioPrueba:
    def __init__(self, id, nombre):
        self.id = id
        self.nombre = nombre

def test_agregar_usuario_valido():
    v = Vivienda("Casa centro")
    u = UsuarioPrueba(1, "Carlos")
    v.agregar_usuario(u)
    assert len(v.usuarios) == 1
    assert v.usuarios[0].nombre == "Carlos"

def test_eliminar_usuario_por_id():
    v = Vivienda("Casa centro")
    u1 = HabitacionPrueba(1, "Ruben")
    u2 = HabitacionPrueba(2, "Diego")
    v.agregar_usuario(u1)
    v.agregar_usuario(u2)

    v.eliminar_usuario(1)

    assert len(v.usuarios) == 1
    assert v.usuarios[0].id == 2
    
