from conn.conexion_bd import connect_to_mysql 
import mysql.connector
from .interfaces.tipo_interfaz import DataAccessDao
from dominio.tipo import Tipo
from mysql.connector import errorcode


class TipoDao(DataAccessDao):
    def get(self, id):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM tipos WHERE id=%s"
                cursor.execute(query, (id,))
                row = cursor.fetchone()
                if row:
                    return Tipo(row[0], row[1])
                return None
            except mysql.connector.Error as err:
                raise err

    def get_all(self) -> list:
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM tipos"
                cursor.execute(query)
                rows = cursor.fetchall()
                return [Tipo(row[1], row[0]) for row in rows]
            except mysql.connector.Error as err:
                raise err

    def create(self, tipo: Tipo):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "INSERT INTO tipos(id, nombre) VALUES (%s, %s)"
                cursor.execute(query, (tipo.id, tipo.nombren))
                conn.commit()
            except mysql.connector.Error as err:
                raise err
    def update(self, tipo: Tipo):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "UPDATE tipos SET nombre=%s, WHERE  id=%s"
                cursor.execute(query, (tipo.nombre, tipo.id))
                conn.commit()
            except mysql.connector.Error as err:
                raise err

    def delete(self, id):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "DELETE FROM tipos WHERE id=%s"
                cursor.execute(query, (id,))
                conn.commit()
            except mysql.connector.Error as err:
                raise err