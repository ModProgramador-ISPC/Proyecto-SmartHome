from conn.conexion_bd import connect_to_mysql 
import mysql.connector
from .interfaces.habitacion_interfaz import DataAccessDao
from dominio.habitacion import Habitacion
from mysql.connector import errorcode


class HabitacionDao(DataAccessDao):
    def get(self, id):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM habitacion WHERE id=%s"
                cursor.execute(query, (id,))
                row = cursor.fetchone()
                if row:
                    return Habitacion(row[0], row[1])
                return None
            except mysql.connector.Error as err:
                raise err

    #conn = connect_to_mysql()
    def get_all(self) -> list:
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM habitacion"
                cursor.execute(query)
                rows = cursor.fetchall()
                return [Habitacion(row[0], row[1]) for row in rows]
            except mysql.connector.Error as err:
                raise err

    def create(self, habitacion: Habitacion):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "INSERT INTO habitacion(id, nombre) VALUES (%s, %s)"
                cursor.execute(query, (habitacion.id, habitacion.nombren))
                conn.commit()
            except mysql.connector.Error as err:
                raise err
    def update(self, habitacion: Habitacion):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "UPDATE habitacion SET nombre=%s, WHERE  id=%s"
                cursor.execute(query, (habitacion.nombre, habitacion.id))
                conn.commit()
            except mysql.connector.Error as err:
                raise err

    def delete(self, id):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "DELETE FROM habitacion WHERE id=%s"
                cursor.execute(query, (id,))
                conn.commit()
            except mysql.connector.Error as err:
                raise err