from .usuario import Usuario
class Administrador(Usuario):
    def __init__(self, dni: int, nombre: str, apellido: str, password: str, telefono: int, rol: str):
        super().__init__(dni, nombre, apellido, password, telefono, rol)

    def modificar_roles(self, usuario: Usuario, nuevo_rol: str):
        usuario.rol = nuevo_rol

    def eliminar_usuario(self, vivienda: Vivienda, usuario: Usuario):
        if usuario in vivienda.usuarios:
            vivienda.usuarios.remove(usuario)




            