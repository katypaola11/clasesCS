from abc import ABC, abstractmethod

class EstrategiaDescuento(ABC):

    @abstractmethod
    def aplicar_descuento(self, precio):
        pass


class SinDescuento(EstrategiaDescuento):

    def aplicar_descuento(self, precio):
        return precio


class DescuentoEstudiante(EstrategiaDescuento):

    def aplicar_descuento(self, precio):
        return precio * 0.80


class DescuentoVIP(EstrategiaDescuento):

    def aplicar_descuento(self, precio):
        return precio * 0.60


class Tienda:

    def __init__(self, estrategia):
        self.estrategia = estrategia

    def calcular_precio(self, precio):
        return self.estrategia.aplicar_descuento(precio)


tienda_normal = Tienda(SinDescuento())
tienda_estudiante = Tienda(DescuentoEstudiante())
tienda_vip = Tienda(DescuentoVIP())

precio = 100

print(f"Precio normal: ${tienda_normal.calcular_precio(precio)}")
print(f"Precio estudiante: ${tienda_estudiante.calcular_precio(precio)}")
print(f"Precio VIP: ${tienda_vip.calcular_precio(precio)}")