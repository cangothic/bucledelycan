# ep. 006 · A estrella: la búsqueda que sabe hacia dónde mirar
import heapq


# cuántas casillas le faltan a cada ficha para llegar a su lugar, sumadas
def manhattan(estado, lado=3):
    total = 0
    for pos, ficha in enumerate(estado):
        if ficha == 0:
            continue
        fila, col = divmod(pos, lado)
        fila_meta, col_meta = divmod(ficha - 1, lado)
        total += abs(fila - fila_meta) + abs(col - col_meta)
    return total


# el buscador del ep. 005 con una cola de prioridad: sale primero el de menor f = g + h
def a_estrella(inicio, es_objetivo, vecinos, h):
    cola = [(h(inicio), 0, inicio)]     # (f, g, estado)
    costo = {inicio: 0}
    explorados = set()
    while cola:
        f, g, estado = heapq.heappop(cola)
        if estado in explorados:
            continue
        explorados.add(estado)
        if es_objetivo(estado):
            return g, len(explorados)
        for v in vecinos(estado):
            if v not in costo or g + 1 < costo[v]:
                costo[v] = g + 1
                heapq.heappush(cola, (g + 1 + h(v), g + 1, v))
    return None, len(explorados)


# las acciones del ep. 005, para un tablero de 3 x 3 o de 4 x 4
def vecinos_de(lado):
    def vecinos(estado):
        hueco = estado.index(0)
        fila, col = divmod(hueco, lado)
        for df, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            f, c = fila + df, col + dc
            if 0 <= f < lado and 0 <= c < lado:
                otro = f * lado + c
                nuevo = list(estado)
                nuevo[hueco], nuevo[otro] = nuevo[otro], 0
                yield tuple(nuevo)
    return vecinos


# armado: 1, 2, 3… en orden y el hueco al final
def armado(estado):
    return estado == tuple(range(1, len(estado))) + (0,)


def ceros(estado):
    return 0        # una pista que no dice nada: queda la búsqueda a ciegas


DIFICIL = (8, 6, 7, 2, 5, 4, 3, 0, 1)
QUINCE = (0, 2, 4, 8, 1, 7, 3, 6, 10, 5, 11, 12, 9, 14, 13, 15)

if __name__ == "__main__":
    print("Manhattan del tablero más difícil:", manhattan(DIFICIL))
    for nombre, h in (("a ciegas", ceros), ("A estrella", manhattan)):
        movimientos, explorados = a_estrella(DIFICIL, armado, vecinos_de(3), h)
        print(f"{nombre:10}  {movimientos} movimientos, {explorados} explorados")

    movimientos, explorados = a_estrella(QUINCE, armado, vecinos_de(4), lambda e: manhattan(e, 4))
    print(f"15 piezas   {movimientos} movimientos, {explorados} explorados")

    # la pausa activa
    print("Manhattan de la pausa:", manhattan((8, 1, 3, 4, 0, 2, 7, 6, 5)))
