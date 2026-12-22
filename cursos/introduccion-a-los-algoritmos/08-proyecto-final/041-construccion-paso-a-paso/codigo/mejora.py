# ep. 041 · La mejora: primero la casilla con menos opciones
# De sudoku.py solo cambia qué casilla se llena.
import time

from sudoku import es_valido, tablero

intentos = 0


def menos_opciones(tablero):
    mejor, cuantas = None, 10
    for f in range(9):
        for c in range(9):
            if tablero[f][c] == 0:
                opciones = sum(es_valido(tablero, f, c, n)
                               for n in range(1, 10))
                if opciones < cuantas:
                    mejor, cuantas = (f, c), opciones
    return mejor  # None si no queda ninguna


def resolver(tablero):
    global intentos
    vacia = menos_opciones(tablero)  # antes: encontrar_vacia
    if vacia is None:
        return True
    f, c = vacia
    for n in range(1, 10):
        if es_valido(tablero, f, c, n):
            intentos += 1
            tablero[f][c] = n
            if resolver(tablero):
                return True
            tablero[f][c] = 0
    return False


if __name__ == "__main__":
    vacias = sum(fila.count(0) for fila in tablero)
    inicio = time.perf_counter()
    resolver(tablero)
    ms = (time.perf_counter() - inicio) * 1000
    print(intentos, "intentos,", round(ms), "ms")

    assert intentos == vacias == 51  # sin un solo retroceso
