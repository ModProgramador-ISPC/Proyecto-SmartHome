class Vivienda:
    def __init__(self, nombre: str, id: int = None):
        self.id = id
        self.nombre = nombre
        self.habitaciones =  []
        self.dispositivos = []


        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena de texto")

        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío")

        if id is not None:
            if not isinstance(id, int) or id <= 0:
                raise ValueError("El id debe ser un entero positivo o None")