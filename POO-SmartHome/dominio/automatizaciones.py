class Automatizacion:
    def __init__(self, id: int, nombre: str, dispositivos: list):
        self.__id = id
        self.__nombre = nombre
        self.__dispositivos = dispositivos
        self.__estado = "apagado"

    @property
    def id(self):
        return self.__id

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str):
        self.__nombre = nombre

    @property
    def dispositivos(self):
        return self.__dispositivos

    @dispositivos.setter
    def dispositivos(self, dispositivos: str):
        self.__dispositivos = dispositivos

    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, estado: str):
        self.__estado = estado
    
    def prender(self):
        self.estado = "encendido"
        return f"Automatizacion {self.nombre.capitalize()} activada"
    
    def apagar(self):
        self.estado = "apagado"
        return f"Automatizacion {self.nombre.capitalize()} desactivada"
    
    def esta_activo(self):
        return self.estado == "encendido"