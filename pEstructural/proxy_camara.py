from abc import ABC, abstractmethod

class Camara(ABC):

    @abstractmethod
    def grabar(self):
        pass


class CamaraReal(Camara):

    def __init__(self, ubicacion):
        self.ubicacion = ubicacion

    def grabar(self):
        print(f"Grabando desde la cámara en {self.ubicacion}")


class ProxyCamara(Camara):

    def __init__(self, ubicacion, usuario):
        self.ubicacion = ubicacion
        self.usuario = usuario
        self.camara_real = None

  

    def grabar(self):
        if self.usuario == "admin":
            if self.camara_real is None:
                print("Inicializando cámara real...")
                self.camara_real = CamaraReal(self.ubicacion)
            self.camara_real.grabar()
        else:
            print(f"Acceso denegado a la cámara en {self.ubicacion} para el usuario {self.usuario}")


camara1 = ProxyCamara("Entrada principal", "admin")
camara1.grabar()

camara2 = ProxyCamara("Entrada principal", "invitado")
camara2.grabar()