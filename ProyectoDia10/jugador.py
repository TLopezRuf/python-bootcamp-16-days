from ProyectoDia10.config import ALTO_PANTALLA, ANCHO_PANTALLA


class Repartidor:
    ANCHO = 64
    ALTO = 100
    VELOCIDAD = 0.35

    def __init__(self, x, y, imagen):
        self.x = x
        self.y = y
        self.ancho = self.ANCHO
        self.alto = self.ALTO
        self.velocidad = self.VELOCIDAD
        self.imagen = imagen
        self.cambio_x = 0
        self.cambio_y = 0

    def centro_golpe(self):
        return self.x + 32, self.y + 50

    def centro_disparo(self):
        return self.x + 16, self.y + 34

    def actualizar_movimiento(self, ancho_pantalla=ANCHO_PANTALLA, alto_pantalla=ALTO_PANTALLA):
        self.x += self.cambio_x
        self.y += self.cambio_y

        if self.x < -33:
            self.x = -33
        if self.x > ancho_pantalla - 31:
            self.x = ancho_pantalla - 31
        if self.y < -40:
            self.y = -40
        if self.y > alto_pantalla - 37:
            self.y = alto_pantalla - 37

    def dibujar(self, superficie, ahora_ms, invulnerable_hasta, intervalo_parpadeo, es_game_over):
        es_invulnerable = (not es_game_over) and (ahora_ms < invulnerable_hasta)
        visible = not es_invulnerable or ((ahora_ms // intervalo_parpadeo) % 2 == 0)
        if visible:
            superficie.blit(self.imagen, (self.x, self.y))