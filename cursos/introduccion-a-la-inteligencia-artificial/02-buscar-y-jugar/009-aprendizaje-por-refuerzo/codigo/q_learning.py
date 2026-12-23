# ep. 009 · Q-learning: un ratón aprende a salir de un laberinto con premios y castigos
import numpy as np

# R ratón, Q queso, m miga, T ratonera, # pared
LABERINTO = ["R.....",
             ".####.",
             "...m#.",
             ".##.#T",
             ".....Q"]
PREMIO = {"Q": 10, "m": 1, "T": -10}
ACCIONES = [(-1, 0), (1, 0), (0, -1), (0, 1)]      # arriba, abajo, izquierda, derecha


# el mundo: el ratón nunca ve el mapa, solo puede llamar a esta función
def paso(casilla, accion, laberinto=LABERINTO):
    f = casilla[0] + ACCIONES[accion][0]
    c = casilla[1] + ACCIONES[accion][1]
    if not (0 <= f < 5 and 0 <= c < 6):
        return casilla, 0, False        # se sale: se queda donde está
    letra = laberinto[f][c]
    if letra == "#":
        return casilla, 0, False        # una pared
    return (f, c), PREMIO.get(letra, 0), letra in PREMIO


# epsilon_inicial = 0 apaga la exploración
def entrenar(semilla=9, laberinto=LABERINTO, epsilon_inicial=1, intentos=500):
    Q = np.zeros((5, 6, 4))
    rng = np.random.default_rng(semilla)
    alfa, gamma = 0.5, 0.9
    historia = []
    for intento in range(intentos):
        epsilon = epsilon_inicial * (1 - intento / intentos)
        casilla, fin, pasos = (0, 0), False, 0
        while not fin:
            fila = Q[casilla]
            if rng.random() < epsilon:
                accion = rng.integers(4)
            else:
                mejores = np.flatnonzero(fila == fila.max())
                accion = rng.choice(mejores)
            nueva, premio, fin = paso(casilla, accion, laberinto)
            futuro = 0 if fin else Q[nueva].max()
            Q[casilla][accion] += alfa * (
                premio + gamma * futuro - Q[casilla][accion])
            casilla = nueva
            pasos += 1
        historia.append((pasos, laberinto[casilla[0]][casilla[1]]))
    return Q, historia


def flechas(Q, laberinto=LABERINTO):
    return "\n".join(" ".join(laberinto[f][c] if laberinto[f][c] in "#QmT" else "↑↓←→"[Q[f, c].argmax()]
                              for c in range(6)) for f in range(5))


def resumen(historia):
    donde = [letra for _, letra in historia]
    return {"queso": donde.count("Q"), "miga": donde.count("m"), "ratonera": donde.count("T")}


SIN_MIGA = [fila.replace("m", ".") for fila in LABERINTO]

if __name__ == "__main__":
    _, historia = entrenar(laberinto=SIN_MIGA, epsilon_inicial=0)
    print("sin miga, sin explorar:", historia[0], historia[1], "… al final", historia[-1])

    _, historia = entrenar(epsilon_inicial=0)
    print("con miga, sin explorar:", resumen(historia), "… al final", historia[-1])

    Q, historia = entrenar()
    print("con miga, explorando:  ", resumen(historia), "… al final", historia[-1])
    print(flechas(Q))
    print("junto a la miga: comerla", round(Q[2, 2, 3], 2), "· volver", round(Q[2, 2, 2], 2))
