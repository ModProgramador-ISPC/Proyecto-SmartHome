from dao.interfaces.usuario_interfaz import UsuarioDaoInterfaz
from conn.conexion_bd import connect_to_mysql 
import mysql.connector
from .interfaces.usuario_interfaz import DataAccessDao
from dominio.usuario import Usuario


class UsuarioDao(UsuarioDaoInterfaz):
    def get(self, dni):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM usuarios WHERE dni=%s"
                cursor.execute(query, (dni,))
                row = cursor.fetchone()
                if row:
                    return Usuario(row[0], row[1], row[2], row[3], row[4], row[5])
                return None
            except mysql.connector.Error as err:
                raise err

    #conn = connect_to_mysql()
    def get_all(self) -> list:
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM usuarios"
                cursor.execute(query)
                rows = cursor.fetchall()
                return [Usuario(row[0], row[1], row[2], row[3], row[4], row[5]) for row in rows]
            except mysql.connector.Error as err:
                raise err

    def create(self, usuario: Usuario):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "INSERT INTO usuarios(dni, nombre, apellido, telefono, contrasena, rol_id) VALUES (%s, %s, %s, %s, %s, %s)"
                cursor.execute(query, (usuario.dni, usuario.nombre, usuario.apellido, usuario.telefono, usuario.password, usuario.rol))
                conn.commit()
            except mysql.connector.Error as err:
                raise err
    def update(self, usuario: Usuario):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "UPDATE usuarios SET nombre=%s, apellido=%s, telefono=%s, contrasena=%s, rol_id=%s WHERE  dni=%s"
                cursor.execute(query, (usuario.nombre, usuario.apellido, usuario.telefono, usuario.password, usuario.rol, usuario.dni))
                conn.commit()
            except mysql.connector.Error as err:
                raise err

    def delete(self, dni):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "DELETE FROM usuarios WHERE  dni=%s"
                cursor.execute(query, (dni,))
                conn.commit()
            except mysql.connector.Error as err:
                raise err
    