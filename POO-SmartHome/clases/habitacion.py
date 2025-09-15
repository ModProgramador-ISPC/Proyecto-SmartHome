class Habitacion:
    def __init__(self, nombre: str, id: int = None):
        self.id = id
        self.nombre = nombre
        self.dispositivos = []


        if not isinstance(nombre, str):
            raise ValueError("El nombre debe ser una cadena de texto")

        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío")

        if id is not None:
            if not isinstance(id, int) or id <= 0:
                raise ValueError("El id debe ser un entero positivo o None")
  

    def agregar_dispositivo(self, dispositivo):
        self.dispositivos.append(dispositivo)

    def eliminar_dispositivo(self, dispositivo_id):
        for dispositivo in self.dispositivos:
            if dispositivo.id == dispositivo_id:
                self.dispositivos.remove(dispositivo)
                break