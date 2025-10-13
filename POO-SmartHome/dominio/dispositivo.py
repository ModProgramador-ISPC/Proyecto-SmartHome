class Dispositivo:
    def __init__(self, nombre: str, marca: str, modelo: str, estado: bool, id_tipo: int = None, id_habitacion: int = None, id: int = None):
        self.__id = id
        self.__nombre = nombre
        if not nombre or str(nombre).strip() == "":
            raise ValueError("El nombre no puede estar vacío")
        self.__marca = marca
        self.__modelo = modelo
        self.__estado = estado
        self.__id_tipo = id_tipo
        self.__id_habitacion = id_habitacion

    # Encapsulamiento
    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, id_: int):
        self.__id = id_

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre_: str):
        self.__nombre = nombre_

    @property
    def marca(self):
        return self.__marca

    @marca.setter
    def marca(self, marca_: str):
        self.__marca = marca_

    @property
    def modelo(self):
        return self.__modelo

    @modelo.setter
    def modelo(self, modelo_: str):
        self.__modelo = modelo_

    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, estado_: bool):
        self.__estado = estado_

    @property
    def id_tipo(self):
        return self.__id_tipo

    @id_tipo.setter
    def id_tipo(self, id_tipo_: int):
        self.__id = id_tipo_
 
    @property
    def id_habitacion(self):
        return self.__id_habitacion

    @id_habitacion.setter
    def id_habitacion(self, id_habitacion_: int):
        self.__id = id_habitacion_


    def encender(self):
        self.estado = True

    def apagar(self):
        self.estado = False
