from .automatizaciones import Automatizacion
class Usuario:
    def __init__(self, dni: int, nombre: str, apellido: str, telefono: str, password: str, rol: int, viviendas: list = [], automatizaciones: list = []):

        self.__dni = dni
        self.__nombre = nombre
        self.__apellido = apellido
        self.__telefono = telefono
        self.__password = password
        self.__rol = rol
        self.__viviendas = viviendas

        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena de texto")

        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío")

        if apellido.strip() == "":
            raise ValueError("El apellido no puede estar vacío")

        if not isinstance(dni, int) or dni <= 0:
                raise ValueError("El id debe ser un entero positivo o None")
  
    @property
    def dni(self):
        return self.__dni

    @dni.setter
    def dni(self, dni: int):
        self.__dni = dni

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str):
        self.__nombre = nombre

    @property
    def apellido(self):
        return self.__apellido

    @apellido.setter
    def apellido(self, apellido: str):
        self.__apellido = apellido

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, password: str):
        self.__password = password

    @property
    def telefono(self):
        return self.__telefono

    @telefono.setter
    def telefono(self, telefono: int):
        self.__telefono = telefono

    @property
    def rol(self):
        return self.__rol

    @rol.setter
    def rol(self, rol: str):
        self.__rol = rol

    @property
    def viviendas(self):
        return self.__viviendas

    @viviendas.setter
    def viviendas(self, viviendas ):
        self.__viviendas = viviendas
    
    def agregar_vivienda(self, vivienda):
        self.viviendas.append(vivienda)

    def eliminar_vivienda(self, vivienda_id):
        for vivienda in self.viviendas:
            if vivienda.id == vivienda_id:
                self.viviendas.remove(vivienda)
                break
