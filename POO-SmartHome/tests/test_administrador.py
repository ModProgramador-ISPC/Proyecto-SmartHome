import pytest
from dominio.administrador import Administrador
from dominio.usuario import Usuario

def test_modificar_roles():
   
    admin = Administrador(
        dni=1,
        nombre="Admin",
        apellido="System",
        password="12345678",
        telefono=111111,
        rol="admin"
    )

    usuario = Usuario(
        dni=2,
        nombre="Juan",
        apellido="Pérez",
        password="12345678",
        telefono=222222,
        rol="user"
    )

    
    assert usuario.rol == "user"

   
    admin.modificar_roles(usuario, "admin")

    
    assert usuario.rol == "admin"
    

