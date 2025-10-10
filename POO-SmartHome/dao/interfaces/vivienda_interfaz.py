from abc import ABC, abstractmethod
from interfaces.data_access_dao import DataAccessDao


class ViviendaDaoInterface(DataAccessDao, ABC):
    @abstractmethod
    def agregar_usuario(self, vivienda_id: int, usuario_id: int):
        pass

    @abstractmethod
    def eliminar_usuario(self, vivienda_id: int, usuario_id: int):
        pass

    @abstractmethod
    def agregar_habitacion(self, vivienda_id: int, habitacion_id: int):
        pass

    @abstractmethod
    def eliminar_habitacion(self, vivienda_id: int, habitacion_id: int):
        pass

    @abstractmethod
    def obtener_info(self, vivienda_id: int) -> dict:
        pass