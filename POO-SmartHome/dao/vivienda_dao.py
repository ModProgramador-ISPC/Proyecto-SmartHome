from dao.interfaces.vivienda_interfaz import ViviendaDaoInterface
from dominio.vivienda import Vivienda
from conn.conexion_bd import connect_to_mysql
import mysql.connector

class ViviendaDao(ViviendaDaoInterface):
    def get(self, id):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM viviendas WHERE id=%s"
                cursor.execute(query, (id,))
                row = cursor.fetchone()
                if row:
                    return Vivienda(row[0], row[1], row[2], row[3])
                return None
            except mysql.connector.Error as err:
                raise err

    def get_all(self) -> list:
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM viviendas"
                cursor.execute(query)
                rows = cursor.fetchall()
                return [Vivienda(row[0], row[1], row[2], row[3]) for row in rows]
            except mysql.connector.Error as err:
                raise err

    def create(self, vivienda: Vivienda):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "INSERT INTO viviendas(id, nombre, direccion, id_usuario) VALUES (%s, %s, %s, %s)"
                cursor.execute(query, (vivienda.id, vivienda.nombre, vivienda.direccion, vivienda.id_usuario))
                conn.commit()
            except mysql.connector.Error as err:
                raise err

    def update(self, vivienda: Vivienda):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "UPDATE viviendas SET nombre=%s, direccion=%s, id_usuario=%s WHERE id=%s"
                cursor.execute(query, (vivienda.nombre, vivienda.direccion, vivienda.id_usuario, vivienda.id))
                conn.commit()
            except mysql.connector.Error as err:
                raise err

    def delete(self, id):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "DELETE FROM viviendas WHERE id=%s"
                cursor.execute(query, (id,))
                conn.commit()
            except mysql.connector.Error as err:
                raise err


