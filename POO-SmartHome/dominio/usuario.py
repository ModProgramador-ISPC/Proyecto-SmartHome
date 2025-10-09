from .automatizaciones import Automatizacion
class Usuario:
    def __init__(self, dni: int, nombre: str, apellido: str, telefono: str, password: str, rol: int, viviendas: list = [], automatizaciones: list = []):

        self.__dni = dni
        self.__nombre = nombre
        self.__apellido = apellido
        self.__telefono = telefono
        self.__password = password
        self.__rol = rol
        self.viviendas = viviendas
        self.automatizaciones = automatizaciones

        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena de texto")

        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío")
        
        if not isinstance(apellido, str):
            raise ValueError("El nombre debe ser una cadena de texto")

        if apellido.strip() == "":
            raise ValueError("El apellido no puede estar vacío")

        # if not isinstance(password, str):
        #     raise ValueError("El password debe ser una cadena de texto")

        # if len(password.strip()) < 8:
        #     raise ValueError("El password debe tener mas de 7 caracteres")

        
        if not isinstance(dni, int) or dni <= 0:
                raise ValueError("El id debe ser un entero positivo o None")
  
        # if not isinstance(telefono, int) or telefono <= 0:
        #         raise ValueError("El telefono debe ser un entero positivo o None")
  
        #if rol.strip() != "admin" and rol.strip() != 'user':
        #    raise ValueError("El rol debe ser admin o user")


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
    
    def agregar_vivienda(self, vivienda):
        self.viviendas.append(vivienda)

    def eliminar_vivienda(self, vivienda_id):
        for vivienda in self.viviendas:
            if vivienda.id == vivienda_id:
                self.viviendas.remove(vivienda)
                break

    def agregar_automatizacion(self, id, nombre_automatizacion, lista_dispositivos):
        self.automatizaciones.append(Automatizacion(id, nombre_automatizacion, lista_dispositivos))

    def eliminar_automatizacion(self, automatizacion_id):
        for automatizacion in self.automatizaciones:
            if automatizacion.id == automatizacion_id:
                self.automatizaciones.remove(automatizacion)
                break