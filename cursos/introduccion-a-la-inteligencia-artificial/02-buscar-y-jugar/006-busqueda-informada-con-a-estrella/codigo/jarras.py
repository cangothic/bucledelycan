# ep. 006 · Lo prometido en el ep. 005: 4 litros con una jarra de 3, otra de 5 y una llave de agua
from collections import deque


# estado: (litros en la de 3, litros en la de 5)
def vecinos(estado):
    a, b = estado
    yield 3, b                      # llenar la de 3
    yield a, 5                      # llenar la de 5
    yield 0, b                      # vaciar la de 3
    yield a, 0                      # vaciar la de 5
    x = min(a, 5 - b)
    yield a - x, b + x              # pasar de la de 3 a la de 5
    x = min(b, 3 - a)
    yield a + x, b - x              # pasar de la de 5 a la de 3


# el mismo buscador del ep. 005
def busqueda_en_anchura(inicio, es_objetivo, vecinos):
    padre = {inicio: None}
    cola = deque([inicio])
    while cola:
        estado = cola.popleft()
        if es_objetivo(estado):
            ruta = []
            while estado is not None:
                ruta.append(estado)
                estado = padre[estado]
            return ruta[::-1], len(padre)
        for v in vecinos(estado):
            if v not in padre:
                padre[v] = estado
                cola.append(v)
    return None, len(padre)


if __name__ == "__main__":
    ruta, _ = busqueda_en_anchura((0, 0), lambda e: 4 in e, vecinos)
    print(len(ruta) - 1, "pasos:", " → ".join(map(str, ruta)))
    _, alcanzables = busqueda_en_anchura((0, 0), lambda e: False, vecinos)
    print(alcanzables, "estados alcanzables")
