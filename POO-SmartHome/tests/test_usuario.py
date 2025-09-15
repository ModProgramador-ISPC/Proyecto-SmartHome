import pytest
from clases.usuario import Usuario
from clases.vivienda import Vivienda

usuario = Usuario(27346748,'nombre','apellido', '123',3585768264,'admin')

def test_usuario():
    assert usuario.dni == 27346748, 'no es correcta '
    assert usuario.nombre == 'nombre', 'no es correcta '
    assert usuario.apellido == 'apellido', 'no es correcta '
    assert usuario.password == '123', 'no es correcta '
    assert usuario.telefono == 3585768264, 'no es correcta '
    assert usuario.rol == 'admin', 'no es correcta '

#Clase para prueva de lista de viviendas
# class Vivienda:
#     def __init__(self, nombre, id):
#         self.id = id
#         self.nombre = nombre

agregar_vivienda = Vivienda('my casa', 1)
agregar_otra_vivienda = Vivienda('my otra casa', 2)

def test_agregar_viviendas_lista():
    usuario.agregar_vivienda(agregar_vivienda)
    usuario.agregar_vivienda(agregar_otra_vivienda)
    assert usuario.viviendas == [agregar_vivienda, agregar_otra_vivienda]

def test_eliminar_vivienda_lista():
    usuario.eliminar_vivienda(1)
    assert usuario.viviendas == [agregar_otra_vivienda]


usuario.agregar_automatizacion(1, 'automatizacion1', ['luz', 'cafetera'])
def test_agregar_automatizaciones_lista():
    assert usuario.automatizaciones[0].id == 1
    assert usuario.automatizaciones[0].nombre == 'automatizacion1'
    assert usuario.automatizaciones[0].dispositivos == ['luz', 'cafetera']

def test_eliminar_automatizacion_lista():
    usuario.eliminar_automatizacion(1)
    assert len(usuario.automatizaciones) == 0