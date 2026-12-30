import math
import random
import pygame
from ProyectoDia10.config import (
    ALTO_PANTALLA,
    ANCHO_PANTALLA,
    DURACION_INVULNERABLE_MS,
    INTERVALO_DISPARO_MS,
    INTERVALO_ENEMIGO_MS,
    INTERVALO_PARPADEO_MS,
    VIDAS_INICIALES,
    cargar_recursos,
    sonido_disparo,
    sonido_golpe,
    sonido_vida_perdida,
)
from ProyectoDia10.entidades import Gato, Perro
from ProyectoDia10.jugador import Repartidor
from ProyectoDia10.proyectiles import Pizza


def crear_enemigo_aleatorio(recursos):
    if random.random() < 0.35:
        return Gato.crear_desde_borde(recursos['gato'])
    return Perro.crear_desde_borde(recursos['perro'])


def buscar_enemigo_mas_cercano(origen_x, origen_y, lista_enemigos):
    enemigo_cercano = None
    menor_distancia = None

    for enemigo_actual in lista_enemigos:
        dx = enemigo_actual.x - origen_x
        dy = enemigo_actual.y - origen_y
        dist = math.hypot(dx, dy)
        if menor_distancia is None or dist < menor_distancia:
            menor_distancia = dist
            enemigo_cercano = enemigo_actual

    return enemigo_cercano, menor_distancia


def lanzar_pizza(jugador_actual, lista_enemigos, lista_pizzas, pizza_img):
    sonido_disparo.play()
    objetivo, dist = buscar_enemigo_mas_cercano(jugador_actual.x, jugador_actual.y, lista_enemigos)
    if objetivo is None or dist is None or dist == 0:
        return

    centro_rep_x, centro_rep_y = jugador_actual.centro_disparo()
    centro_enemigo_x, centro_enemigo_y = objetivo.centro()

    nueva_pizza = Pizza.apuntar_hacia_enemigo(
        centro_rep_x,
        centro_rep_y,
        centro_enemigo_x,
        centro_enemigo_y,
        pizza_img,
    )
    if nueva_pizza is not None:
        lista_pizzas.append(nueva_pizza)


def resolver_colisiones(pizzas, enemigos, puntaje):
    pizzas_existentes = []
    enemigos_existentes = list(enemigos)

    for pizza_actual in pizzas:
        pizza_choco = False
        centro_pizza_x, centro_pizza_y = pizza_actual.centro()

        for enemigo_actual in enemigos_existentes[:]:
            centro_enemigo_x, centro_enemigo_y = enemigo_actual.centro()
            distancia = math.hypot(centro_pizza_x - centro_enemigo_x, centro_pizza_y - centro_enemigo_y)

            if distancia < enemigo_actual.radio_colision:
                enemigos_existentes.remove(enemigo_actual)
                pizza_choco = True
                sonido_golpe.play()
                puntaje += 100
                break

        if not pizza_choco:
            pizzas_existentes.append(pizza_actual)

    return pizzas_existentes, enemigos_existentes, puntaje


def formatear_tiempo_ms(ms):
    segundos_totales = max(0, ms // 1000)
    minutos = segundos_totales // 60
    segundos = segundos_totales % 60
    return f'{minutos}:{segundos:02d}'


def dibujar_vidas(pantalla, corazon_img, cantidad_vidas):
    for i in range(cantidad_vidas):
        x = 12 + i * 38
        y = 12
        pantalla.blit(corazon_img, (x, y))


def dibujar_cronometro(pantalla, fuente, ms):
    texto_tiempo = formatear_tiempo_ms(ms)
    superficie = fuente.render(texto_tiempo, True, (255, 255, 255))
    rect = superficie.get_rect(center=(400, 26))
    pantalla.blit(superficie, rect)


def dibujar_puntaje(pantalla, fuente, puntaje):
    texto = fuente.render(f'Puntaje: {puntaje}', True, (255, 255, 255))
    pantalla.blit(texto, (650, 10))


def mostrar_game_over(pantalla, recursos, jugador, enemigos, pizzas, ms_jugados, puntaje_final):
    fuente_hud = pygame.font.Font(None, 36)
    fuente_game_over = pygame.font.Font(None, 84)
    fuente_estadisticas = pygame.font.Font(None, 42)

    overlay = pygame.Surface((ANCHO_PANTALLA, ALTO_PANTALLA), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 175))

    titulo = fuente_game_over.render('GAME OVER', True, (255, 70, 70))
    titulo_rect = titulo.get_rect(center=(400, 225))

    tiempo_texto = fuente_estadisticas.render(
        f'Tiempo jugado: {formatear_tiempo_ms(ms_jugados)}', True, (255, 255, 255)
    )
    tiempo_rect = tiempo_texto.get_rect(center=(400, 310))

    puntaje_texto = fuente_estadisticas.render(
        f'Puntaje: {puntaje_final}', True, (255, 255, 255)
    )
    puntaje_rect = puntaje_texto.get_rect(center=(400, 360))

    esperando_cierre = True
    while esperando_cierre:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                esperando_cierre = False
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                esperando_cierre = False

        pantalla.blit(recursos['fondo'], (0, 0))
        jugador.dibujar(pantalla, 0, 0, INTERVALO_PARPADEO_MS, True)
        for enemigo_actual in enemigos:
            enemigo_actual.dibujar(pantalla)
        for pz in pizzas:
            pz.dibujar(pantalla)

        dibujar_vidas(pantalla, recursos['corazon'], 0)
        dibujar_cronometro(pantalla, fuente_hud, ms_jugados)
        dibujar_puntaje(pantalla, fuente_hud, puntaje_final)

        pantalla.blit(overlay, (0, 0))
        pantalla.blit(titulo, titulo_rect)
        pantalla.blit(tiempo_texto, tiempo_rect)
        pantalla.blit(puntaje_texto, puntaje_rect)
        pygame.display.update()

    pygame.quit()


def ejecutar_juego():
    pantalla = pygame.display.set_mode((ANCHO_PANTALLA, ALTO_PANTALLA))
    pygame.display.set_caption('Pizza Survivor')
    recursos = cargar_recursos()
    pygame.display.set_icon(recursos['icono'])

    pygame.mixer.music.play(-1)

    fuente_hud = pygame.font.Font(None, 36)
    jugador = Repartidor(368, 440, recursos['repartidor'])

    vidas = VIDAS_INICIALES
    invulnerable_hasta_ms = 0
    puntaje = 0
    tiempo = pygame.time.get_ticks()
    ahora_ms = tiempo
    tiempo_final_ms = None
    game_over = False

    ultimo_disparo_ms = 0
    pizzas = []

    ultimo_enemigo_ms = 0
    enemigos = [Perro.crear_desde_borde(recursos['perro'])]

    se_ejecuta = True
    while se_ejecuta:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                se_ejecuta = False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_a:
                    jugador.cambio_x -= jugador.velocidad
                if evento.key == pygame.K_d:
                    jugador.cambio_x = jugador.velocidad
                if evento.key == pygame.K_w:
                    jugador.cambio_y -= jugador.velocidad
                if evento.key == pygame.K_s:
                    jugador.cambio_y = jugador.velocidad
            if evento.type == pygame.KEYUP:
                if evento.key in (pygame.K_a, pygame.K_d):
                    jugador.cambio_x = 0
                if evento.key in (pygame.K_s, pygame.K_w):
                    jugador.cambio_y = 0

        if not game_over:
            tiempo = pygame.time.get_ticks()
            ahora_ms = tiempo
            jugador.actualizar_movimiento()

        if ahora_ms - ultimo_enemigo_ms >= INTERVALO_ENEMIGO_MS:
            enemigos.append(crear_enemigo_aleatorio(recursos))
            ultimo_enemigo_ms = ahora_ms

        for enemigo_actual in enemigos:
            enemigo_actual.mover_hacia(jugador.x, jugador.y)

        if ahora_ms >= invulnerable_hasta_ms:
            centro_rep_x, centro_rep_y = jugador.centro_golpe()
            for enemigo_actual in enemigos:
                centro_enemigo_x, centro_enemigo_y = enemigo_actual.centro()
                if math.hypot(centro_rep_x - centro_enemigo_x, centro_rep_y - centro_enemigo_y) < 45:
                    vidas -= 1
                    sonido_vida_perdida.play()
                    invulnerable_hasta_ms = ahora_ms + DURACION_INVULNERABLE_MS
                    if vidas <= 0:
                        vidas = 0
                        tiempo_final_ms = tiempo
                        jugador.cambio_x = 0
                        jugador.cambio_y = 0
                        game_over = True
                        se_ejecuta = False
                    break

        if not game_over:
            if ahora_ms - ultimo_disparo_ms >= INTERVALO_DISPARO_MS:
                lanzar_pizza(jugador, enemigos, pizzas, recursos['pizza'])
                ultimo_disparo_ms = ahora_ms

            pizzas_activas = []
            for pz in pizzas:
                pz.mover()
                if not pz.esta_fuera_de_pantalla():
                    pizzas_activas.append(pz)
            pizzas = pizzas_activas

            pizzas, enemigos, puntaje = resolver_colisiones(pizzas, enemigos, puntaje)

        pantalla.blit(recursos['fondo'], (0, 0))
        jugador.dibujar(pantalla, ahora_ms, invulnerable_hasta_ms, INTERVALO_PARPADEO_MS, game_over)

        dibujar_vidas(pantalla, recursos['corazon'], vidas)
        dibujar_cronometro(pantalla, fuente_hud, tiempo_final_ms if tiempo_final_ms is not None else tiempo)
        dibujar_puntaje(pantalla, fuente_hud, puntaje)

        for enemigo_actual in enemigos:
            enemigo_actual.dibujar(pantalla)
        for pz in pizzas:
            pz.dibujar(pantalla)

        pygame.display.update()

    tiempo_a_mostrar = tiempo_final_ms if tiempo_final_ms is not None else tiempo
    if game_over:
        pygame.mixer.music.stop()
        mostrar_game_over(pantalla, recursos, jugador, enemigos, pizzas, tiempo_a_mostrar, puntaje)
    else:
        pygame.quit()


if __name__ == '__main__':
    ejecutar_juego()