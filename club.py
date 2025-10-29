class Club:
    def __init__ (self, nombre, descripcion ,ubicacion, presidente, fecha_fundacion):
        self.nombre = nombre
        self.descripcion = descripcion
        self.ubicacion = ubicacion
        self.presidente = presidente
        self.fecha_fundacion = fecha_fundacion
        
def mostrar_info(self):
    print(f"nombre: {self.nombre}")
    print(f"descripcion: {self.descripcion}")
    print(f"ubicacion: {self.ubicacion}")
    print(f"presidente: {self.presidente}")
    print(f"fecha_fundacion: {self.fecha_fundacion}")

def get_presidente(self):
    return self.presidente    

def set_presidente(self, presidente):
    self.presidente = presidente

def get_fecha_fundacion(self):
    return self.fecha_fundacion    

def set_fecha_fundacion(self, fecha_fundacion):
    self.fecha_fundacion = fecha_fundacion