import pytest
from clases.administrador import Administrador
from clases.usuario import Usuario

def test_modificar_roles():
   
    admin = Administrador(
        dni=1,
        nombre="Admin",
        apellido="System",
        password="1234",
        telefono=111111,
        rol="admin"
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
        rol="admin"
    )

    usuario = Usuario(
        dni=2,
        nombre="Juan",
        apellido="Pérez",
        password="abcd",
        telefono=222222,
        rol="user"
    )
    

