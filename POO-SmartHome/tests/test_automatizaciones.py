import pytest
from dominio.automatizaciones import Automatizacion

def test_crear_automatizacion():
    auto = Automatizacion(id=1, nombre="luces", dispositivos=["lampara", "ventilador"])
    assert auto.id == 1
    assert auto.nombre == "luces"
    assert len(auto.dispositivos) == 2

def test_prender():
    auto = Automatizacion(id=1, nombre="luces", dispositivos=["lampara"])
    resultado = auto.prender()
    assert resultado == "Automatizacion Luces activada"  

def test_apagar():  
    auto = Automatizacion(id=1, nombre="luces", dispositivos=["lampara"])
    resultado = auto.apagar()
    assert resultado == "Automatizacion Luces desactivada"  

def test_estado_inicial():
    auto = Automatizacion(id=1, nombre="luces", dispositivos=["lampara"])
    assert auto.estado == "apagado"
    assert auto.esta_activo() == False

def test_estado_despues_de_prender():
    auto = Automatizacion(id=1, nombre="luces", dispositivos=["lampara"])
    auto.prender()
    assert auto.estado == "encendido"
    assert auto.esta_activo() == True

def test_estado_despues_de_apagar():
    auto = Automatizacion(id=1, nombre="luces", dispositivos=["lampara"])
    auto.prender()  # Primero prender
    auto.apagar()   # Luego apagar
    assert auto.estado == "apagado"
    assert auto.esta_activo() == False