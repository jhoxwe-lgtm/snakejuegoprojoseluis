import asyncio
import random
import sys

import pygame

pygame.init()

ANCHO = 600
ALTO = 600
TAMANO_CELDA = 20
FPS = 10

NEGRO = (18, 18, 24)
VERDE = (70, 220, 100)
ROJO = (245, 80, 80)
BLANCO = (245, 245, 245)
GRIS = (110, 110, 120)

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Gusanito")
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont("arial", 28)
fuente_pequena = pygame.font.SysFont("arial", 20)


def nueva_comida(serpiente):
    espacios_libres = [
        (x, y)
        for x in range(0, ANCHO, TAMANO_CELDA)
        for y in range(0, ALTO, TAMANO_CELDA)
        if (x, y) not in serpiente
    ]
    return random.choice(espacios_libres) if espacios_libres else None


def dibujar_texto(texto, fuente_usada, color, centro):
    imagen = fuente_usada.render(texto, True, color)
    pantalla.blit(imagen, imagen.get_rect(center=centro))


def dibujar(serpiente, comida, puntos, game_over):
    pantalla.fill(NEGRO)

    # Cuadrícula sencilla para que el tablero sea más fácil de seguir.
    for x in range(0, ANCHO, TAMANO_CELDA):
        pygame.draw.line(pantalla, (30, 30, 38), (x, 0), (x, ALTO))
    for y in range(0, ALTO, TAMANO_CELDA):
        pygame.draw.line(pantalla, (30, 30, 38), (0, y), (ANCHO, y))

    if comida is not None:
        pygame.draw.rect(
            pantalla,
            ROJO,
            (comida[0], comida[1], TAMANO_CELDA, TAMANO_CELDA),
            border_radius=5,
        )

    for indice, segmento in enumerate(serpiente):
        color = (110, 245, 130) if indice == 0 else VERDE
        rect = pygame.Rect(segmento[0], segmento[1], TAMANO_CELDA, TAMANO_CELDA)
        pygame.draw.rect(pantalla, color, rect, border_radius=5)

    dibujar_texto(f"Puntos: {puntos}", fuente_pequena, BLANCO, (65, 18))

    if game_over:
        pygame.draw.rect(pantalla, (0, 0, 0), (45, 240, ANCHO - 90, 120), border_radius=12)
        dibujar_texto("¡Fin del juego!", fuente, BLANCO, (ANCHO // 2, 275))
        dibujar_texto("Pulsa R para volver a jugar", fuente_pequena, GRIS, (ANCHO // 2, 320))

    pygame.display.flip()


def reiniciar():
    serpiente = [(300, 300), (280, 300), (260, 300)]
    direccion = (TAMANO_CELDA, 0)
    return serpiente, direccion, nueva_comida(serpiente), 0


async def main():
    serpiente, direccion, comida, puntos = reiniciar()
    game_over = False
    jugando = True

    while jugando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                jugando = False
            elif evento.type == pygame.KEYDOWN:
                if game_over and evento.key == pygame.K_r:
                    serpiente, direccion, comida, puntos = reiniciar()
                    game_over = False
                elif not game_over:
                    if evento.key in (pygame.K_UP, pygame.K_w) and direccion != (0, TAMANO_CELDA):
                        direccion = (0, -TAMANO_CELDA)
                    elif evento.key in (pygame.K_DOWN, pygame.K_s) and direccion != (0, -TAMANO_CELDA):
                        direccion = (0, TAMANO_CELDA)
                    elif evento.key in (pygame.K_LEFT, pygame.K_a) and direccion != (TAMANO_CELDA, 0):
                        direccion = (-TAMANO_CELDA, 0)
                    elif evento.key in (pygame.K_RIGHT, pygame.K_d) and direccion != (-TAMANO_CELDA, 0):
                        direccion = (TAMANO_CELDA, 0)

        if not game_over and jugando:
            cabeza_x, cabeza_y = serpiente[0]
            dx, dy = direccion
            nueva_cabeza = ((cabeza_x + dx) % ANCHO, (cabeza_y + dy) % ALTO)
            come = nueva_cabeza == comida
            cuerpo_a_comprobar = serpiente if come else serpiente[:-1]

            if nueva_cabeza in cuerpo_a_comprobar:
                game_over = True
            else:
                serpiente.insert(0, nueva_cabeza)
                if come:
                    puntos += 1
                    comida = nueva_comida(serpiente)
                else:
                    serpiente.pop()
                if comida is None:
                    game_over = True

        dibujar(serpiente, comida, puntos, game_over)
        reloj.tick(FPS)
        # Cede el control al navegador para que pueda dibujar y recibir eventos.
        await asyncio.sleep(0)

    pygame.quit()
    sys.exit()


asyncio.run(main())
