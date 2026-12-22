# ep. 041 · Un resolvedor de Sudoku con backtracking
# El plan:
# - entra un tablero incompleto; sale resuelto, o un aviso
# - estructura: una lista de 9 listas; 0 = casilla vacía
# - funciones: encontrar_vacia, es_valido y resolver
import time

tablero = [[5, 3, 0, 0, 7, 0, 0, 0, 0],
           [6, 0, 0, 1, 9, 5, 0, 0, 0],
           [0, 9, 8, 0, 0, 0, 0, 6, 0],
           [8, 0, 0, 0, 6, 0, 0, 0, 3],
           [4, 0, 0, 8, 0, 3, 0, 0, 1],
           [7, 0, 0, 0, 2, 0, 0, 0, 6],
           [0, 6, 0, 0, 0, 0, 2, 8, 0],
           [0, 0, 0, 4, 1, 9, 0, 0, 5],
           [0, 0, 0, 0, 8, 0, 0, 7, 9]]
intentos = 0  # números puestos, contando los que se borran


def encontrar_vacia(tablero):
    for f in range(9):
        for c in range(9):
            if tablero[f][c] == 0:
                return f, c
    return None  # no queda ninguna


def es_valido(tablero, f, c, n):
    if n in tablero[f]:  # la fila
        return False
    if any(tablero[i][c] == n for i in range(9)):  # la columna
        return False
    f0, c0 = f // 3 * 3, c // 3 * 3  # la esquina de su caja
    return all(tablero[f0 + i][c0 + j] != n
               for i in range(3) for j in range(3))


def resolver(tablero):
    global intentos
    vacia = encontrar_vacia(tablero)
    if vacia is None:
        return True  # no hay vacías: resuelto
    f, c = vacia
    for n in range(1, 10):
        if es_valido(tablero, f, c, n):
            intentos += 1
            tablero[f][c] = n
            if resolver(tablero):
                return True
            tablero[f][c] = 0  # retroceder
    return False  # ningún número funcionó


def imprimir(tablero):
    for f, fila in enumerate(tablero):
        if f in (3, 6):
            print("------+-------+------")
        cajas = [fila[i:i + 3] for i in (0, 3, 6)]
        print(" | ".join(" ".join(map(str, caja)) for caja in cajas))


if __name__ == "__main__":
    inicio = time.perf_counter()
    if resolver(tablero):
        ms = (time.perf_counter() - inicio) * 1000
        imprimir(tablero)
        print(intentos, "intentos,", round(ms), "ms")
    else:
        print("no tiene solución")

    assert intentos == 4208
    del_1_al_9 = list(range(1, 10))
    columnas = [list(columna) for columna in zip(*tablero)]
    assert all(sorted(g) == del_1_al_9 for g in tablero + columnas)
    assert resolver(tablero)  # ya lleno: no hay nada que hacer
    imposible = [[0, 2, 3, 4, 5, 6, 7, 8, 9], [1] + [0] * 8]
    imposible += [[0] * 9 for _ in range(7)]
    assert not resolver(imposible)  # la esquina solo admite el 1
