import math
from ProyectoDia10.config import ALTO_PANTALLA, ANCHO_PANTALLA


class Pizza:
    ANCHO = 32
    ALTO = 32
    VELOCIDAD = 0.75

    def __init__(self, x, y, vx, vy, imagen):
        self.x = x
        self.y = y
        self.ancho = self.ANCHO
        self.alto = self.ALTO
        self.vx = vx
        self.vy = vy
        self.imagen = imagen

    def centro(self):
        return self.x + (self.ancho / 2), self.y + (self.alto / 2)

    def mover(self):
        self.x += self.vx
        self.y += self.vy

    def esta_fuera_de_pantalla(self, ancho_pantalla=ANCHO_PANTALLA, alto_pantalla=ALTO_PANTALLA):
        fuera_x = self.x < -40 or self.x > ancho_pantalla + 40
        fuera_y = self.y < -40 or self.y > alto_pantalla + 40
        return fuera_x or fuera_y

    def dibujar(self, superficie):
        superficie.blit(self.imagen, (self.x, self.y))

    @classmethod
    def apuntar_hacia_enemigo(cls, origen_x, origen_y, objetivo_x, objetivo_y, imagen):
        dx = objetivo_x - origen_x
        dy = objetivo_y - origen_y
        distancia = math.hypot(dx, dy)
        if distancia == 0:
            return None

        vx = (dx / distancia) * cls.VELOCIDAD
        vy = (dy / distancia) * cls.VELOCIDAD
        return cls(origen_x, origen_y, vx, vy, imagen)