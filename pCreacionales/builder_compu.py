class Computadora:

    def __init__(self):
        self.procesador = None
        self.ram = None
        self.disco = None

    def __str__(self):
        return f"Computadora con procesador {self.procesador}, RAM {self.ram} y disco {self.disco}"


class ComputadoraBuilder:

    def __init__(self):
        self.reset()

    def reset(self):
        self.computadora = Computadora()

    def build_procesador(self, procesador):
        self.computadora.procesador = procesador
        return self

    def build_ram(self, ram):
        self.computadora.ram = ram
        return self

    def build_disco(self, disco):
        self.computadora.disco = disco
        return self

    def get_computadora(self):
        computadora_final = self.computadora
        self.reset()
        return computadora_final


# Ejemplo de uso
builder = ComputadoraBuilder()

computadora_gamer = builder.build_procesador("Intel i9").build_ram("32GB").build_disco("1TB SSD").get_computadora()
print(computadora_gamer)

computadora_oficina = builder.build_procesador("Intel i5").build_ram("16GB").build_disco("512GB SSD").get_computadora()
print(computadora_oficina)