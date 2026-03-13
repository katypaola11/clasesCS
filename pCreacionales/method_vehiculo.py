from abc import ABC, abstractmethod

# Clase abstracta base - define la estructura de cualquier vehículo
class Vehiculo(ABC):

    def __init__(self, marca, modelo, precio):
        # Atributos protegidos
        self._marca = marca
        self._modelo = modelo
        self.__precio = precio  # Atributo privado

    # Getter del precio (encapsulamiento)
    def get_precio(self):
        return self.__precio

    @abstractmethod
    def conducir(self):
        pass

    @abstractmethod
    def get_tipo(self):
        pass

    def __str__(self):
        return f"{self.get_tipo()} {self._marca} {self._modelo} - ${self.get_precio()}"


# Clase concreta Auto
class Auto(Vehiculo):

    def __init__(self, marca, modelo, precio, puertas):
        super().__init__(marca, modelo, precio)
        self.__puertas = puertas

    def conducir(self):
        print(f"Conduciendo el auto {self._marca} {self._modelo}")

    def get_tipo(self):
        return "Auto"

    def __str__(self):
        return super().__str__() + f" ({self.__puertas} puertas)"


# Clase concreta Moto
class Moto(Vehiculo):

    def __init__(self, marca, modelo, precio, cilindrada):
        super().__init__(marca, modelo, precio)
        self.__cilindrada = cilindrada

    def conducir(self):
        print(f"Conduciendo la moto {self._marca} {self._modelo}")

    def get_tipo(self):
        return "Moto"

    def __str__(self):
        return super().__str__() + f" ({self.__cilindrada} cc)"


# Clase concreta Camion
class Camion(Vehiculo):

    def __init__(self, marca, modelo, precio, capacidad):
        super().__init__(marca, modelo, precio)
        self.__capacidad = capacidad

    def conducir(self):
        print(f"Conduciendo el camión {self._marca} {self._modelo}")

    def get_tipo(self):
        return "Camion"

    def __str__(self):
        return super().__str__() + f" ({self.__capacidad} toneladas)"


# Fábrica - decide qué objeto crear
class VehiculoFactory:

    @staticmethod
    def crear_vehiculo(tipo, marca, modelo, precio, dato_extra):

        if tipo == "auto":
            return Auto(marca, modelo, precio, dato_extra)

        elif tipo == "moto":
            return Moto(marca, modelo, precio, dato_extra)

        elif tipo == "camion":
            return Camion(marca, modelo, precio, dato_extra)

        else:
            print("Tipo de carro no valido:")
            return None


# Inventario de la tienda
class TiendaVehiculos:

    def __init__(self, nombre):
        self.__nombre = nombre
        self.__inventario = []

    def agregar_vehiculo(self, tipo, marca, modelo, precio, dato_extra):

        vehiculo = VehiculoFactory.crear_vehiculo(tipo, marca, modelo, precio, dato_extra)

        if vehiculo is not None:
            self.__inventario.append(vehiculo)
            print("Vehículo agregado:", vehiculo)

    def mostrar_inventario(self):

        print("\nInventario de", self.__nombre)

        for v in self.__inventario:
            print(v)

    def calcular_valor_total(self):

        total = 0

        for v in self.__inventario:
            total = total + v.get_precio()

        return total


# Ejemplo de uso
tienda = TiendaVehiculos("MotorsITSQMET")

tienda.agregar_vehiculo("auto", "Toyota", "Corolla", 25000, 4)
tienda.agregar_vehiculo("moto", "Honda", "CB500", 8000, 500)
tienda.agregar_vehiculo("camion", "Hino", "FC9J", 75000, 8)

tienda.mostrar_inventario()

print("\nValor total del inventario:", tienda.calcular_valor_total())