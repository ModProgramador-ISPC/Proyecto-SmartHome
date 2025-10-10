from dao.usuario_dao import UsuarioDao
from dominio.usuario import Usuario

dao = UsuarioDao()
usuario1 = Usuario(12345678,'jorge','bustamante','3334445666','pass3',1)
#crearUsuario = dao.create(usuario1)
usuario = dao.get(12345678)
print(usuario.apellido)
usuarios = dao.get_all()
print(usuarios[0].nombre)

usuarioUpdate = Usuario(12345678,'roberto','fausto','3334445666','pass3',1)
#dao.update(usuarioUpdate)
#dao.delete(12345678)