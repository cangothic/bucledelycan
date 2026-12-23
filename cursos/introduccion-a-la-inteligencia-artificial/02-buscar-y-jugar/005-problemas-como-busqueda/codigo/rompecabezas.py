# ep. 005 · El rompecabezas de 8 piezas como búsqueda: estados, acciones y objetivo
from collections import deque

# estado: los nueve números del tablero, fila por fila; el 0 es el hueco
OBJETIVO = (1, 2, 3, 4, 5, 6, 7, 8, 0)


# acciones: mover el hueco arriba, abajo, a la izquierda o a la derecha
def vecinos(estado):
    hueco = estado.index(0)
    fila, col = divmod(hueco, 3)
    for df, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        f, c = fila + df, col + dc
        if 0 <= f < 3 and 0 <= c < 3:
            otro = f * 3 + c
            nuevo = list(estado)
            nuevo[hueco], nuevo[otro] = nuevo[otro], 0
            yield tuple(nuevo)


def armado(estado):
    return estado == OBJETIVO


# del objetivo hacia atrás, hasta el inicio
def camino(padre, estado):
    ruta = []
    while estado is not None:
        ruta.append(estado)
        estado = padre[estado]
    return ruta[::-1]


# el buscador no sabe nada de fichas: recibe el problema
def busqueda_en_anchura(inicio, es_objetivo, vecinos):
    padre = {inicio: None}
    cola = deque([inicio])
    while cola:
        estado = cola.popleft()
        if es_objetivo(estado):
            return camino(padre, estado), len(padre) - len(cola)
        for v in vecinos(estado):
            if v not in padre:
                padre[v] = estado
                cola.append(v)
    return None, len(padre)


# lo mismo con una pila: sigue siempre el último tablero que apareció, hasta el fondo
def busqueda_a_fondo(inicio, es_objetivo, vecinos):
    padre = {inicio: None}
    pila = [inicio]
    while pila:
        estado = pila.pop()
        if es_objetivo(estado):
            return camino(padre, estado), len(padre) - len(pila)
        for v in vecinos(estado):
            if v not in padre:
                padre[v] = estado
                pila.append(v)
    return None, len(padre)


DIFICIL = (8, 6, 7, 2, 5, 4, 3, 0, 1)

if __name__ == "__main__":
    ruta, revisados = busqueda_en_anchura(DIFICIL, armado, vecinos)
    print(len(ruta) - 1, "movimientos")
    print(revisados, "tableros revisados")

    ruta, _ = busqueda_a_fondo(DIFICIL, armado, vecinos)
    print("con una pila:", len(ruta) - 1, "movimientos")

    # la pausa activa: el 7 y el 8 al revés
    ruta, revisados = busqueda_en_anchura((1, 2, 3, 4, 5, 6, 8, 7, 0), armado, vecinos)
    print("con el 7 y el 8 al revés:", ruta, "después de revisar", revisados)
