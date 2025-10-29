from club import Club
class ClubCategoria(Club):
    def __init__(socio,actividades):
        super().__init__(self, nombre, descripcion, ubicacion, presidente, fecha_fundacion)
        self.socio = socio
        self.actividades = actividades


def get_socio(self):
    return self.socio    

def set_socio(self, socio):
    self.socio = socio