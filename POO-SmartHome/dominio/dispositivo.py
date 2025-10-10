class Dispositivo:
    def __init__(self, nombre: str, marca: str, modelo: str, estado: bool, tipo: str, id: int = None):
        self.__id = id
        self.nombre = nombre
        if not nombre or str(nombre).strip() == "":
            raise ValueError("El nombre no puede estar vacío")
        self.marca = marca
        self.modelo = modelo
        self.estado = estado
        self.tipo = tipo

    def encender(self):
        self.estado = True

    def apagar(self):
        self.estado = False
