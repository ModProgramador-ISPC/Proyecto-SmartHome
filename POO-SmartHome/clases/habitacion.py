class Habitacion:
    def __init__(self, nombre: str, id: int = None):
        self.nombre = nombre
        self.id = id
        self.dispositivos = []

    def agregar_dispositivo(self, dispositivo):
        self.dispositivos.append(dispositivo)

    def eliminar_dispositivo(self, dispositivo_id):
        for dispositivo in self.dispositivos:
            if dispositivo.id == dispositivo_id:
                self.dispositivos.remove(dispositivo)
                break