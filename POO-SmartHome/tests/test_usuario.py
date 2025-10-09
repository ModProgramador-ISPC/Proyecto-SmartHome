import pytest
from dominio.usuario import Usuario
from dominio.vivienda import Vivienda

usuario = Usuario(123456789,'nombre','apellido','3585672597', '12345678','admin')

def test_usuario():
    assert usuario.dni == 123456789, 'La prueba de dni fallo'
    assert usuario.nombre == 'nombre', 'La prueba de nombre fallo'
    assert usuario.apellido == 'apellido', 'La prueba de apellido fallo'
    assert usuario.telefono == '3585672597', 'La prueba de telefono fallo'
    assert usuario.password == '12345678', 'La prueba de password fallo'
    assert usuario.rol == 'admin', 'La prueba de rol fallo'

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