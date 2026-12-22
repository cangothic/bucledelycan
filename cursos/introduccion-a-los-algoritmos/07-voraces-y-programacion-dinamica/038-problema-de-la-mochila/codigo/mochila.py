# ep. 038 · El problema de la mochila
# Tres formas de llenarla: fuerza bruta, voraz y dinámica.
from itertools import combinations

# cada objeto: nombre, peso en kilos y valor en pesos
objetos = [("cámara", 1, 600), ("laptop", 2, 1000),
           ("consola", 3, 1200), ("libro", 1, 50)]


def fuerza_bruta(objetos, capacidad):
    mejor = 0
    for k in range(len(objetos) + 1):  # cuántos objetos llevas
        for combo in combinations(objetos, k):
            peso = sum(p for _, p, _ in combo)
            valor = sum(v for _, _, v in combo)
            if peso <= capacidad:  # las que caben
                mejor = max(mejor, valor)
    return mejor


def voraz(objetos, capacidad):
    total = 0
    orden = sorted(objetos, key=lambda o: o[2] / o[1],
                   reverse=True)  # valor / peso, de mayor a menor
    for nombre, peso, valor in orden:
        if peso <= capacidad:  # mete lo que quepa
            capacidad -= peso
            total += valor
    return total


def dinamica(objetos, capacidad):
    n = len(objetos)
    # t[i][c]: lo mejor con los primeros i objetos y c kilos
    t = [[0] * (capacidad + 1) for _ in range(n + 1)]
    for i, (nombre, peso, valor) in enumerate(objetos, 1):
        for c in range(capacidad + 1):
            t[i][c] = t[i - 1][c]  # no llevarlo
            if peso <= c:  # llevarlo, si cabe
                t[i][c] = max(t[i][c], valor + t[i - 1][c - peso])
    # reconstrucción desde la esquina, hacia arriba
    llevar, c = [], capacidad
    for i in range(n, 0, -1):
        if t[i][c] != t[i - 1][c]:  # cambió: ese objeto entró
            nombre, peso, valor = objetos[i - 1]
            llevar.append(nombre)
            c -= peso
    return t[n][capacidad], llevar[::-1]


if __name__ == "__main__":
    print("fuerza bruta:", fuerza_bruta(objetos, 5))
    print("voraz:", voraz(objetos, 5))
    valor, llevar = dinamica(objetos, 5)
    print("dinámica:", valor, llevar)

    assert fuerza_bruta(objetos, 5) == 2200
    assert voraz(objetos, 5) == 1650
    assert (valor, llevar) == (2200, ["laptop", "consola"])
    # la pausa activa: los tres primeros objetos, con 4 kilos
    assert dinamica(objetos[:3], 4) == (1800, ["cámara", "consola"])
    for c in range(8):  # la fuerza bruta comprueba a la dinámica
        assert dinamica(objetos, c)[0] == fuerza_bruta(objetos, c)
