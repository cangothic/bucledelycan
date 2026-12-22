# ep. 042 · ¿El Sudoku del ep. 041 tiene una sola solución?
# El mismo resolver, pero contando; con dos soluciones, paras.

# el Sudoku del ep. 041: 30 pistas y 51 casillas vacías
tablero = [[5, 3, 0, 0, 7, 0, 0, 0, 0],
           [6, 0, 0, 1, 9, 5, 0, 0, 0],
           [0, 9, 8, 0, 0, 0, 0, 6, 0],
           [8, 0, 0, 0, 6, 0, 0, 0, 3],
           [4, 0, 0, 8, 0, 3, 0, 0, 1],
           [7, 0, 0, 0, 2, 0, 0, 0, 6],
           [0, 6, 0, 0, 0, 0, 2, 8, 0],
           [0, 0, 0, 4, 1, 9, 0, 0, 5],
           [0, 0, 0, 0, 8, 0, 0, 7, 9]]


# encontrar_vacia y es_valido, iguales que en el ep. 041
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


def contar_soluciones(tablero, limite=2):
    vacia = encontrar_vacia(tablero)
    if vacia is None:
        return 1  # antes, True: ahora suma una y sigue buscando
    f, c = vacia
    total = 0
    for n in range(1, 10):
        if es_valido(tablero, f, c, n):
            tablero[f][c] = n
            total += contar_soluciones(tablero, limite - total)
            tablero[f][c] = 0  # retrocede, como si hubiera fallado
            if total >= limite:  # con dos, ya no es única: para
                return total
    return total


if __name__ == "__main__":
    print("el Sudoku del ep. 041:", contar_soluciones(tablero))
    tablero[2][2] = 0  # sin el 8 de la tercera fila
    print("sin el 8, con límite 2:", contar_soluciones(tablero))
    todas = contar_soluciones(tablero, limite=1000)
    print("sin el 8, todas:", todas)
    tablero[2][2] = 8

    # ¿y si quitas otra pista? las 30, una por una
    pistas = [(f, c) for f in range(9) for c in range(9)
              if tablero[f][c] != 0]
    unicas = 0
    for f, c in pistas:
        pista, tablero[f][c] = tablero[f][c], 0
        unicas += contar_soluciones(tablero) == 1
        tablero[f][c] = pista
    print("sin una pista, sigue única en", unicas, "de", len(pistas))

    assert contar_soluciones(tablero) == 1
    assert todas == 8
    vacio = [[0] * 9 for _ in range(9)]
    assert contar_soluciones(vacio) == 2  # para enseguida
