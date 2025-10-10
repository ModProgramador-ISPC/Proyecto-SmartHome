class Automatizacion:
    def __init__(self, id: int, nombre: str, dispositivos: list):
        self.id = id
        self.nombre = nombre
        self.dispositivos = dispositivos
        self.estado = "apagado"
    
    def prender(self):
        self.estado = "encendido"
        return f"Automatizacion {self.nombre.capitalize()} activada"
    
    def apagar(self):
        self.estado = "apagado"
        return f"Automatizacion {self.nombre.capitalize()} desactivada"
    
    def esta_activo(self):
        return self.estado == "encendido"