class JuegoMemento:

    def __init__(self, nivel, vida, puntos):
        self.nivel = nivel
        self.vida = vida
        self.puntos = puntos


class Juego:

    def __init__(self):
        self.nivel = 1
        self.vida = 100
        self.puntos = 0

    def jugar(self, nivel, vida, puntos):
        self.nivel = nivel
        self.vida = vida
        self.puntos = puntos

    def guardar(self):
        return JuegoMemento(self.nivel, self.vida, self.puntos)

    def restaurar(self, memento):
        self.nivel = memento.nivel
        self.vida = memento.vida
        self.puntos = memento.puntos

    def mostrar(self):
        print(f"Nivel: {self.nivel}, Vida: {self.vida}, Puntos: {self.puntos}")


class HistorialdelJuego:

    def __init__(self):
        self.mementos = []

    def agregar(self, memento):
        self.mementos.append(memento)

    def deshacer(self):
        if self.mementos:
            return self.mementos.pop()


juego = Juego()
historial = HistorialdelJuego()

juego.jugar(1, 100, 0)
historial.agregar(juego.guardar())
juego.mostrar()

juego.jugar(2, 80, 500)
historial.agregar(juego.guardar())
juego.mostrar()

juego.jugar(3, 20, 1000)
juego.mostrar()

juego.restaurar(historial.deshacer())
print("--- Restaurando partida ---")
juego.mostrar()