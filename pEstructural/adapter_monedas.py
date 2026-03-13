class ConversorDolar:

    def convertir_dolar(self, cantidad):
        return cantidad * 1.0


class ConversorEuro:

    def convertir_euro(self, cantidad):
        return cantidad * 0.92


class ConversorLibra:

    def convertir_libra(self, cantidad):
        return cantidad * 0.79


class cambiodeMoneda:

    def __init__(self, conversor):
        self.conversor = conversor

    def convertir(self, cantidad):

        if hasattr(self.conversor, "convertir_dolar"):
            return self.conversor.convertir_dolar(cantidad)

        if hasattr(self.conversor, "convertir_euro"):
            return self.conversor.convertir_euro(cantidad)

        if hasattr(self.conversor, "convertir_libra"):
            return self.conversor.convertir_libra(cantidad)

        raise ValueError("Conversor no soportado")


dolar = cambiodeMoneda(ConversorDolar())
euro = cambiodeMoneda(ConversorEuro())
libra = cambiodeMoneda(ConversorLibra())

print("100 USD =", dolar.convertir(100), "USD")
print("100 USD =", euro.convertir(100), "EUR")
print("100 USD =", libra.convertir(100), "GBP")