# ep. 006 · El mapa con calles cortadas: a ciegas, el buscador de lycan y A estrella
import heapq
from collections import deque

from a_estrella import a_estrella

MAPA = ["......................",
        "......................",
        ".....#...#...#...#....",
        ".....#.#.#.#.#.#.#....",
        "..A....#...#...#....B.",
        ".....##############...",
        "......................",
        "......................",
        "......................"]


def donde(letra):
    for f, fila in enumerate(MAPA):
        if letra in fila:
            return f, fila.index(letra)


A, B = donde("A"), donde("B")


# estado: la esquina (fila, columna); acciones: norte, sur, oeste, este
def vecinos(esquina):
    for df, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        f, c = esquina[0] + df, esquina[1] + dc
        if 0 <= f < len(MAPA) and 0 <= c < len(MAPA[0]) and MAPA[f][c] != "#":
            yield f, c


def llegue(esquina):
    return esquina == B


def manhattan(esquina):
    return abs(esquina[0] - B[0]) + abs(esquina[1] - B[1])


# la búsqueda en anchura del ep. 005: no mira la pista
def a_ciegas(inicio, es_objetivo, vecinos, h):
    cuadras = {inicio: 0}
    cola = deque([inicio])
    while cola:
        estado = cola.popleft()
        if es_objetivo(estado):
            return cuadras[estado], len(cuadras) - len(cola)
        for v in vecinos(estado):
            if v not in cuadras:
                cuadras[v] = cuadras[estado] + 1
                cola.append(v)
    return None, len(cuadras)


# el de lycan: siempre hacia la que parece más cerca, sin contar lo caminado
def voraz(inicio, es_objetivo, vecinos, h):
    cola = [(h(inicio), 0, inicio)]
    vistos = {inicio}
    revisadas = 0
    while cola:
        _, g, estado = heapq.heappop(cola)
        revisadas += 1
        if es_objetivo(estado):
            return g, revisadas
        for v in vecinos(estado):
            if v not in vistos:
                vistos.add(v)
                heapq.heappush(cola, (h(v), g + 1, v))
    return None, revisadas


if __name__ == "__main__":
    print("esquinas libres:", sum(fila.count(".") for fila in MAPA) + 2)
    for nombre, buscador in (("a ciegas", a_ciegas), ("lycan", voraz), ("A estrella", a_estrella)):
        cuadras, revisadas = buscador(A, llegue, vecinos, manhattan)
        print(f"{nombre:10}  {cuadras} cuadras, {revisadas} esquinas revisadas")
