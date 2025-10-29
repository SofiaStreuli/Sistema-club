class Persona:
    def __init__ (self, nombre_completo, edad ,tipo_identificacion, identificacion, nacionalidad):
        self.nombre_completo = nombre_completo
        self.edad = edad
        self.tipo_identificacion = tipo_identificacion
        self.identificacion = identificacion
        self.nacionalidad = nacionalidad
        
def mostrar_info(self):
    print(f"nombre_completo: {self.nombre_completo}")
    print(f"edad: {self.edad}")
    print(f"tipo_identificacion: {self.tipo_identificacion}")
    print(f"identificacion: {self.identificacion}")
    print(f"nacionalidad: {self.nacionalidad}")

def get_tipo_identificacion(self):
    return self.tipo_identificacion    

def set_tipo_identificacion(self, tipo_identificacion):
    self.tipo_identificacion = tipo_identificacion

def get_identificacion(self):
    return self.identificacion    

def set_identificacion(self, identificacion):
    self.identificacion = identificacion

def get_nacionalidad(self):
    return self.nacionalidad    

def set_nacionaidad(self, nacionalidad):
    self.nacionalidad = nacionalidad