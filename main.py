import pygame
import random
import sys

pygame.init()

ANCHO = 600
ALTO = 600
TAMANO_CELDA = 20
NEGRO = (0, 0, 0)
VERDE = (50, 205, 50)
ROJO = (220, 30, 30)
BLANCO = (255, 255, 255)

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Snake")
reloj = pygame.time.Clock()

serpiente = [(100, 100), (80, 100), (60, 100)]
direccion = (TAMANO_CELDA, 0)

comida = (
    random.randrange(0, ANCHO, TAMANO_CELDA),
    random.randrange(0, ALTO, TAMANO_CELDA),
)


def dibujar_texto(texto):
    fuente = pygame.font.SysFont("arial", 32)
    superficie = fuente.render(texto, True, BLANCO)
    rectangulo = superficie.get_rect(center=(ANCHO // 2, ALTO // 2))
    pantalla.blit(superficie, rectangulo)


def nueva_comida():
    while True:
        posicion = (
            random.randrange(0, ANCHO, TAMANO_CELDA),
            random.randrange(0, ALTO, TAMANO_CELDA),
        )
        if posicion not in serpiente:
            return posicion


jugando = True
game_over = False

while jugando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_UP and direccion != (0, TAMANO_CELDA):
                direccion = (0, -TAMANO_CELDA)
            elif evento.key == pygame.K_DOWN and direccion != (0, -TAMANO_CELDA):
                direccion = (0, TAMANO_CELDA)
            elif evento.key == pygame.K_LEFT and direccion != (TAMANO_CELDA, 0):
                direccion = (-TAMANO_CELDA, 0)
            elif evento.key == pygame.K_RIGHT and direccion != (-TAMANO_CELDA, 0):
                direccion = (TAMANO_CELDA, 0)
            elif evento.key == pygame.K_r and game_over:
                serpiente = [(100, 100), (80, 100), (60, 100)]
                direccion = (TAMANO_CELDA, 0)
                comida = nueva_comida()
                game_over = False

    if not game_over:
        cabeza_x, cabeza_y = serpiente[0]
        dx, dy = direccion
        nueva_cabeza = (
            (cabeza_x + dx) % ANCHO,
            (cabeza_y + dy) % ALTO,
        )

        if nueva_cabeza in serpiente:
            game_over = True
        else:
            serpiente.insert(0, nueva_cabeza)

            if nueva_cabeza == comida:
                comida = nueva_comida()
            else:
                serpiente.pop()

    pantalla.fill(NEGRO)

    for segmento in serpiente:
        pygame.draw.rect(
            pantalla,
            VERDE,
            (segmento[0], segmento[1], TAMANO_CELDA, TAMANO_CELDA),
        )

    pygame.draw.rect(
        pantalla,
        ROJO,
        (comida[0], comida[1], TAMANO_CELDA, TAMANO_CELDA),
    )

    if game_over:
        dibujar_texto("Game Over - R para reiniciar")

    pygame.display.flip()
    reloj.tick(10)

pygame.quit()
sys.exit()
