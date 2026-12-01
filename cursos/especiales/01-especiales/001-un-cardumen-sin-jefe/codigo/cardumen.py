# especial · Un cardumen sin jefe
# Los boids de Craig Reynolds (1987): tres reglas locales y ningún jefe.
#
# Necesita pygame:  pip install pygame   (si tu Python es muy nuevo y no instala, pip install pygame-ce)
# Ejecútalo:        python codigo/cardumen.py          (150 peces)
#                   python codigo/cardumen.py 500      (para ver por qué hace falta la rejilla)
# Teclas:  C, la corriente del río · G, la rejilla · el ratón, con el botón presionado, es el tiburón · Esc, salir
# En el título de la ventana: cuántos milisegundos tarda cada paso.
import random
import sys
import time

import pygame
from pygame import Vector2

VISTA, CERCA, RAPIDEZ, FUERZA_MAX = 90, 30, 3.0, 0.08
ANCHO, ALTO = 1280, 720


# ---------------------------------------------------------------- las tres reglas (lo que ves en el video)

class Pez:
    def __init__(self, pos, vel):
        self.pos, self.vel = Vector2(pos), Vector2(vel)


def vecinos(pez, peces, radio):
    return [p for p in peces
            if p is not pez and pez.pos.distance_to(p.pos) < radio]


def separacion(pez, cerca):
    return sum(((pez.pos - p.pos) / max(pez.pos.distance_squared_to(p.pos), 1)
                for p in cerca), Vector2())


def alineacion(pez, vecinos):
    return sum((p.vel for p in vecinos), Vector2()) / len(vecinos)


def cohesion(pez, vecinos):
    return sum((p.pos for p in vecinos), Vector2()) / len(vecinos) - pez.pos


def dirigir(pez, deseada):
    if deseada.length() == 0:
        return Vector2()
    fuerza = deseada.normalize() * RAPIDEZ - pez.vel
    return fuerza.clamp_magnitude(FUERZA_MAX)


# ---------------------------------------------------------------- la rejilla: solo los de las nueve casillas

def armar_rejilla(peces):
    """Parte el agua en casillas del tamaño de lo que ve un pez y apunta quién está en cada una."""
    casillas = {}
    for p in peces:
        casillas.setdefault((int(p.pos.x // VISTA), int(p.pos.y // VISTA)), []).append(p)
    return casillas


def de_la_rejilla(pez, casillas):
    """Los peces de su casilla y de las ocho de alrededor. Los de más lejos, ni los mira."""
    cx, cy = int(pez.pos.x // VISTA), int(pez.pos.y // VISTA)
    return [p for dx in (-1, 0, 1) for dy in (-1, 0, 1) for p in casillas.get((cx + dx, cy + dy), [])]


# ---------------------------------------------------------------- el paso: cada regla es una fuerza, y se suman

CORRIENTE = Vector2(-1.2, 0)   # el río corre hacia la izquierda
VE_AL_TIBURON = 150


def paso(peces, rejilla=False, corriente=False, tiburon=None):
    casillas = armar_rejilla(peces) if rejilla else None
    for pez in peces:
        candidatos = de_la_rejilla(pez, casillas) if rejilla else peces
        vec = vecinos(pez, candidatos, VISTA)
        if vec:
            sep = dirigir(pez, separacion(pez, vecinos(pez, candidatos, CERCA)))
            ali = dirigir(pez, alineacion(pez, vec))
            coh = dirigir(pez, cohesion(pez, vec))
            pez.vel += 1.7 * sep + 1.0 * ali + 0.75 * coh
        if corriente:                  # la cuarta: nadar de frente a la corriente
            pez.vel += 0.9 * dirigir(pez, -CORRIENTE)
        if tiburon is not None and pez.pos.distance_to(tiburon) < VE_AL_TIBURON:
            pez.vel += 4.0 * dirigir(pez, pez.pos - tiburon)   # la quinta: huir, y pesa más que todas
    for pez in peces:
        pez.vel = pez.vel.clamp_magnitude(RAPIDEZ)
        pez.pos += pez.vel
        if corriente:
            pez.pos += CORRIENTE       # el agua lo arrastra
        pez.pos.x %= ANCHO             # lo que sale por un lado entra por el otro
        pez.pos.y %= ALTO


# ---------------------------------------------------------------- dibujar

def triangulo(pantalla, color, pos, vel, largo):
    frente = vel.normalize() if vel.length() else Vector2(1, 0)
    lado = Vector2(-frente.y, frente.x) * largo * 0.35
    pygame.draw.polygon(pantalla, color, [pos + frente * largo, pos - frente * largo * 0.5 + lado,
                                          pos - frente * largo * 0.5 - lado])


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    peces = [Pez((random.uniform(0, ANCHO), random.uniform(0, ALTO)),
                 Vector2(RAPIDEZ, 0).rotate(random.uniform(0, 360))) for _ in range(n)]
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    reloj = pygame.time.Clock()
    rejilla = corriente = False
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT or (evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE):
                pygame.quit()
                return
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_g:
                rejilla = not rejilla
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_c:
                corriente = not corriente
        tiburon = Vector2(pygame.mouse.get_pos()) if pygame.mouse.get_pressed()[0] else None

        inicio = time.perf_counter()
        paso(peces, rejilla, corriente, tiburon)
        ms = (time.perf_counter() - inicio) * 1000

        pantalla.fill((7, 11, 20))
        for pez in peces:
            triangulo(pantalla, (34, 211, 255), pez.pos, pez.vel, 9)
        if tiburon is not None:
            triangulo(pantalla, (255, 46, 154), tiburon, Vector2(1, 0), 22)
        pygame.display.set_caption(f"cardumen · {n} peces · rejilla: {'sí' if rejilla else 'no'} · "
                                   f"corriente: {'sí' if corriente else 'no'} · {ms:.0f} ms por paso")
        pygame.display.flip()
        reloj.tick(60)


if __name__ == "__main__":
    main()
