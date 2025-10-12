from conn.conexion_bd import connect_to_mysql 
import mysql.connector
from dao.interfaces.data_access_dao import DataAccessDao
from dominio.dispositivo import Dispositivo
from mysql.connector import errorcode


class DispositivoDao(DataAccessDao):
    def get(self, id):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM dispositivos WHERE id=%s"
                cursor.execute(query, (id,))
                row = cursor.fetchone()
                if row:
                    return Dispositivo(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
                return None
            except mysql.connector.Error as err:
                raise err

    #conn = connect_to_mysql()
    def get_all(self) -> list:
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "SELECT * FROM dispositivos"
                cursor.execute(query)
                rows = cursor.fetchall()
                return [Dispositivo(
                    nombre=row[1], 
                    marca=row[2], 
                    modelo=row[3], 
                    estado=bool(row[4]), 
                    id_tipo=row[5], 
                    id_habitacion=row[6],
                    id=row[0]
                    ) 
                    for row in rows]
            
            except mysql.connector.Error as err:
                raise err

    def create(self, dispositivo: Dispositivo):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "INSERT INTO dispositivos(id, nombre, marca, modelo, estado, id_tipo, id_habitacion) VALUES (%s, %s, %s, %s, %s, %s, %s)"
                cursor.execute(query, (dispositivo.id, dispositivo.nombre, dispositivo.marca, dispositivo.modelo, dispositivo.estado, dispositivo.id_tipo, dispositivo.id_habitacion))
                conn.commit()
            except mysql.connector.Error as err:
                raise err
    def update(self, dispositivo: Dispositivo):

        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "UPDATE dispositivos SET nombre=%s, marca=%s, modelo=%s, id_tipo=%s, id_habitacion=%s WHERE  id=%s"
                cursor.execute(query, (dispositivo.nombre, dispositivo.marca, dispositivo.modelo, dispositivo.id_tipo, dispositivo.id_habitacion, dispositivo.id))
                conn.commit()
            except mysql.connector.Error as err:
                raise err

    def delete(self, id):
        with connect_to_mysql() as conn:
            try:
                cursor = conn.cursor()
                query = "DELETE FROM dispositivos WHERE id=%s"
                cursor.execute(query, (id,))
                conn.commit()
            except mysql.connector.Error as err:
                raise err