import math
import random
import pygame
from ProyectoDia10.config import ALTO_PANTALLA, ANCHO_PANTALLA


class Enemigo:
    def __init__(self, x, y, ancho, alto, velocidad, imagen, radio_colision=30):
        self.x = x
        self.y = y
        self.ancho = ancho
        self.alto = alto
        self.velocidad = velocidad
        self.imagen = imagen
        self.radio_colision = radio_colision

    def centro(self):
        return self.x + (self.ancho / 2), self.y + (self.alto / 2)

    def mover_hacia(self, objetivo_x, objetivo_y):
        dx = objetivo_x - self.x
        dy = objetivo_y - self.y
        distancia = math.hypot(dx, dy)
        if distancia > 0:
            self.x += (dx / distancia) * self.velocidad
            self.y += (dy / distancia) * self.velocidad

    def dibujar(self, superficie):
        superficie.blit(self.imagen, (self.x, self.y))


class Perro(Enemigo):
    ANCHO = 54
    ALTO = 64
    VELOCIDAD = 0.15

    def __init__(self, x, y, imagen):
        super().__init__(
            x=x,
            y=y,
            ancho=self.ANCHO,
            alto=self.ALTO,
            velocidad=self.VELOCIDAD,
            imagen=imagen,
            radio_colision=30,
        )

    @classmethod
    def crear_desde_borde(cls, imagen, ancho_pantalla=ANCHO_PANTALLA, alto_pantalla=ALTO_PANTALLA):
        lado = random.choice(['arriba', 'abajo', 'izquierda', 'derecha'])

        if lado == 'arriba':
            x = random.randint(0, ancho_pantalla - cls.ANCHO)
            y = -cls.ALTO
        elif lado == 'abajo':
            x = random.randint(0, ancho_pantalla - cls.ANCHO)
            y = alto_pantalla
        elif lado == 'izquierda':
            x = -cls.ANCHO
            y = random.randint(0, alto_pantalla - cls.ALTO)
        else:
            x = ancho_pantalla
            y = random.randint(0, alto_pantalla - cls.ALTO)

        return cls(x, y, imagen)


class Gato(Enemigo):
    ANCHO = 48
    ALTO = 48
    VELOCIDAD = 0.24

    def __init__(self, x, y, imagen):
        super().__init__(
            x=x,
            y=y,
            ancho=self.ANCHO,
            alto=self.ALTO,
            velocidad=self.VELOCIDAD,
            imagen=imagen,
            radio_colision=26,
        )

    @classmethod
    def crear_desde_borde(cls, imagen, ancho_pantalla=ANCHO_PANTALLA, alto_pantalla=ALTO_PANTALLA):
        lado = random.choice(['arriba', 'abajo', 'izquierda', 'derecha'])

        if lado == 'arriba':
            x = random.randint(0, ancho_pantalla - cls.ANCHO)
            y = -cls.ALTO
        elif lado == 'abajo':
            x = random.randint(0, ancho_pantalla - cls.ANCHO)
            y = alto_pantalla
        elif lado == 'izquierda':
            x = -cls.ANCHO
            y = random.randint(0, alto_pantalla - cls.ALTO)
        else:
            x = ancho_pantalla
            y = random.randint(0, alto_pantalla - cls.ALTO)

        return cls(x, y, imagen)