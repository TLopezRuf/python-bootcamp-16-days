import pygame

pygame.init()
pygame.mixer.init()

ANCHO_PANTALLA = 800
ALTO_PANTALLA = 600

VIDAS_INICIALES = 3
DURACION_INVULNERABLE_MS = 1500
INTERVALO_PARPADEO_MS = 100

INTERVALO_DISPARO_MS = 2500
INTERVALO_ENEMIGO_MS = 2000

# Cargar efectos de sonido y música de fondo
sonido_disparo = pygame.mixer.Sound('ProyectoDia10/disparo.mp3')
sonido_golpe = pygame.mixer.Sound('ProyectoDia10/golpe.mp3')
sonido_vida_perdida = pygame.mixer.Sound('ProyectoDia10/vida_perdida.mp3')

pygame.mixer.music.load('ProyectoDia10/MusicaFondo.mp3')
pygame.mixer.music.set_volume(0.25)


def cargar_recursos():
    icono = pygame.image.load('ProyectoDia10/pizza.png')
    fondo = pygame.transform.scale(
        pygame.image.load('ProyectoDia10/fondo.png'),
        (ANCHO_PANTALLA, ALTO_PANTALLA),
    )

    repartidor_img = pygame.transform.scale(
        pygame.image.load('ProyectoDia10/repartidor.png'),
        (64, 100),
    )
    perro_img = pygame.transform.scale(
        pygame.image.load('ProyectoDia10/perro.png'),
        (54, 64),
    )
    gato_img = pygame.transform.scale(
        pygame.image.load('ProyectoDia10/gato.png'),
        (48, 48),
    )
    pizza_img = pygame.transform.scale(
        pygame.image.load('ProyectoDia10/pizza.png'),
        (32, 32),
    )
    corazon_img = pygame.transform.scale(
        pygame.image.load('ProyectoDia10/corazon.png'),
        (32, 32),
    )

    return {
        'icono': icono,
        'fondo': fondo,
        'repartidor': repartidor_img,
        'perro': perro_img,
        'gato': gato_img,
        'pizza': pizza_img,
        'corazon': corazon_img,
    }