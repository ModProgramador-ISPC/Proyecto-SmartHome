class Vivienda:
    def __init__(self, nombre: str, id: int = None):
        self.__id = id
        self.__nombre = nombre
        self.__habitaciones =  []
        self.__usuarios = []

        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena de texto")

        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío")

        if id is not None:
            if not isinstance(id, int) or id <= 0:
                raise ValueError("El id debe ser un entero positivo o None")
            


# Encapsulamiento
    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, id_: int):
        if not isinstance(id_, int) or id_ <= 0:
            raise ValueError("El id debe ser un entero positivo")
        self.__id = id_

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str):
        self.__nombre = nombre

    @property
    def habitaciones(self):
        return self.__habitaciones

    @habitaciones.setter
    def habitaciones(self, habitaciones):
        self.__habitaciones = habitaciones

    @property
    def usuarios(self):
        return self.__usuarios

    @usuarios.setter
    def usuarios(self, usuarios):
        self.__usuarios = usuarios
            
    def agregar_habitacion(self, habitacion):
        self.habitaciones.append(habitacion)
        
    def eliminar_habitacion(self, habitacion_id):
        for h in self.habitaciones:
            if h.id == habitacion_id:
                self.habitaciones.remove(h)
                break


    def agregar_usuario(self, usuario):
        self.usuarios.append(usuario)
        
    def eliminar_usuario(self, usuario_id):
        for u in self.usuarios:
            if u.id == usuario_id:
                self.usuarios.remove(u)
                break


    def obtener_info(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "habitaciones": [h.nombre for h in self.habitaciones if hasattr(h, 'nombre')],
            "usuarios": [u.nombre for u in self.usuarios if hasattr(u, 'nombre')]
        }
