class Habitacion:
    def __init__(self, nombre: str, id: int = None):
        self.__id = id
        self.__nombre = nombre
        self.__dispositivos = []


        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena de texto")

        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío")

        if id is not None:
            if not isinstance(id, int) or id <= 0:
                raise ValueError("El id debe ser un entero positivo o None")
    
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

    def agregar_dispositivo(self, dispositivo):
        self.dispositivos.append(dispositivo)

    def eliminar_dispositivo(self, dispositivo_id):
        for dispositivo in self.dispositivos:
            if dispositivo.id == dispositivo_id:
                self.dispositivos.remove(dispositivo)
                break