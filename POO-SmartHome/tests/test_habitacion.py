import pytest

from dominio.habitacion import Habitacion
from dominio.dispositivo import Dispositivo

habitacion = Habitacion('cocina', 1)
def test_crear_habitacion():
    assert habitacion.nombre == 'cocina'
    assert habitacion.id == 1
    assert habitacion.dispositivos == []

crear_dispositivo = Dispositivo('nombre', 'marca', 'modelo', False, 1, 3, 1)
crear_dispositivo2 = Dispositivo('nombre', 'marca', 'modelo', False, 2, 2, 2)
def test_agregar_dispositivo():
    habitacion.agregar_dispositivo(crear_dispositivo)
    habitacion.agregar_dispositivo(crear_dispositivo2)
    assert habitacion.dispositivos[0].id == 1
    assert habitacion.dispositivos[0].nombre == 'nombre'
    assert habitacion.dispositivos[0].marca == 'marca'
    assert habitacion.dispositivos[0].modelo == 'modelo'
    assert habitacion.dispositivos[0].estado == False
    assert habitacion.dispositivos[0].id_tipo == 1
    assert habitacion.dispositivos[0].id_habitacion == 3

def test_eliminart_dispositivo():
    habitacion.eliminar_dispositivo(1)
    assert len(habitacion.dispositivos) == 1