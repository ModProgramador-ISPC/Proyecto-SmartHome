class Dispositivo:
    def __init__(self, nombre: str, marca: str, modelo: str, estado: bool, id: int = None, id_tipo: int = None, id_habitacion: int = None):
        self.__id = id
        self.nombre = nombre
        if not nombre or str(nombre).strip() == "":
            raise ValueError("El nombre no puede estar vacío")
        self.marca = marca
        self.modelo = modelo
        self.estado = estado
        self.id_tipo = id_tipo
        self.id_habitacion = id_habitacion



    # Encapsulamiento
    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, id_: int):
        self.__id = id_



    def encender(self):
        self.estado = True

    def apagar(self):
        self.estado = False
