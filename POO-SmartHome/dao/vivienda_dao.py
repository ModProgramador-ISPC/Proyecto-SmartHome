from dominio.vivienda import Vivienda
from conn.conexion_bd import connect_to_mysql
from interfaces.data_access_dao import DataAccessDao

class ViviendaDAO(DataAccessDao):
    def __init__(self):
        self.conn = connect_to_mysql()

    def create(self, vivienda: Vivienda):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO viviendas (nombre) VALUES (%s)",
            (vivienda.nombre,)
        )
        vivienda.id = cursor.lastrowid
        self.conn.commit()

    def get(self, id: int):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id, nombre FROM viviendas WHERE id = %s",
            (id,)
        )
        fila = cursor.fetchone()
        if fila:
            return Vivienda(nombre=fila[1], id=fila[0])
        return None

    def get_all(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, nombre FROM viviendas")
        filas = cursor.fetchall()
        return [Vivienda(nombre=f[1], id=f[0]) for f in filas]

    def update(self, vivienda: Vivienda):
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE viviendas SET nombre = %s WHERE id = %s",
            (vivienda.nombre, vivienda.id)
        )
        self.conn.commit()

    def delete(self, id: int):
        cursor = self.conn.cursor()
        cursor.execute(
            "DELETE FROM viviendas WHERE id = %s",
            (id,)
        )
        self.conn.commit()

    def agregar_usuario(self, vivienda_id: int, usuario_id: int):
        pass

    def eliminar_usuario(self, vivienda_id: int, usuario_id: int):
        pass

    def agregar_habitacion(self, vivienda_id: int, habitacion_id: int):
        pass

    def eliminar_habitacion(self, vivienda_id: int, habitacion_id: int):
        pass

    def obtener_info(self, vivienda_id: int):
        vivienda = self.get(vivienda_id)
        if vivienda:
            return vivienda.obtener_info()
        return {}

