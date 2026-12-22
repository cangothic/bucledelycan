# ep. 037 · Tabulación
# Programación dinámica de abajo hacia arriba, sin recursión.
import timeit


def fib_tabla(n):
    if n == 0:
        return 0  # una tabla de una sola casilla: no hay tabla[1]
    tabla = [0] * (n + 1)
    tabla[1] = 1
    for i in range(2, n + 1):
        tabla[i] = tabla[i - 1] + tabla[i - 2]
    return tabla[n]


def monedas_tabla(monto, monedas):
    # tabla[x]: el mínimo de monedas para pagar x
    tabla = [0] + [float("inf")] * monto
    for x in range(1, monto + 1):
        for moneda in monedas:
            if moneda <= x:  # solo las que caben
                tabla[x] = min(tabla[x], 1 + tabla[x - moneda])
    return tabla[monto]


def caminos_tabla(filas, columnas):
    # una casilla por esquina; los bordes se quedan en 1
    t = [[1] * columnas for _ in range(filas)]
    for f in range(1, filas):
        for c in range(1, columnas):
            t[f][c] = t[f - 1][c] + t[f][c - 1]
    return t[-1][-1]


def fib(n):
    a, b = 0, 1  # las dos últimas casillas, nada más
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    print(monedas_tabla(48, (1, 3, 6, 12, 24, 30)))
    print(caminos_tabla(11, 11))  # 10 × 10 cuadras
    tiempos = timeit.repeat(lambda: fib(10000), number=1, repeat=5)
    print(len(str(fib(10000))), "cifras en",
          f"{min(tiempos) * 1000:.1f} ms")

    assert monedas_tabla(48, (1, 3, 6, 12, 24, 30)) == 2
    assert caminos_tabla(11, 11) == 184756
    assert len(str(fib(10000))) == 2090
    assert fib_tabla(10000) == fib(10000)
    assert [fib_tabla(n) for n in range(7)] == [0, 1, 1, 2, 3, 5, 8]
    tabla = [monedas_tabla(x, (1, 3, 4)) for x in range(11)]
    assert tabla[:7] == [0, 1, 2, 1, 1, 2, 2]
    assert tabla[7:] == [2, 2, 3, 3]  # la pausa activa
