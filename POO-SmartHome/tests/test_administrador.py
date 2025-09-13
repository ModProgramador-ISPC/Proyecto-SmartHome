import pytest
from clases import Administrador, Usuario, Vivienda

def test_modificar_roles():
   
    admin = Administrador(
        dni=1,
        nombre="Admin",
        apellido="System",
        password="1234",
        telefono=111111,
        rol="admin",
        field="super"
    )

    usuario = Usuario(
        dni=2,
        nombre="Juan",
        apellido="Pérez",
        password="abcd",
        telefono=222222,
        rol="user"
    )

    
    assert usuario.rol == "user"

   
    admin.modificar_roles(usuario, "editor")

    
    assert usuario.rol == "editor"


def test_eliminar_usuario():
    
    admin = Administrador(
        dni=1,
        nombre="Admin",
        apellido="System",
        password="1234",
        telefono=111111,
        rol="admin",
        field="super"
    )

    usuario = Usuario(
        dni=2,
        nombre="Juan",
        apellido="Pérez",
        password="abcd",
        telefono=222222,
        rol="user"
    )

    vivienda = Vivienda(id=1, direccion="Calle Falsa 123")
    vivienda.usuarios.append(usuario)

   
    assert usuario in vivienda.usuarios

    
    admin.eliminar_usuario(vivienda, usuario)

    
    assert usuario not in vivienda.usuarios
