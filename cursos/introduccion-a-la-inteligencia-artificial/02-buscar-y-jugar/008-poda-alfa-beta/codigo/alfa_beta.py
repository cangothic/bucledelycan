# ep. 008 · Poda alfa-beta: la misma respuesta que minimax, sin mirar todas las jugadas
from math import inf

LINEAS = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
          (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))
ORDEN = (4, 0, 2, 6, 8, 1, 3, 5, 7)     # primero el centro, después las esquinas y al final los lados
visitados = 0


def ganador(t):
    for a, b, c in LINEAS:
        if t[a] != " " and t[a] == t[b] == t[c]:
            return t[a]
    return None


def poner(t, i, ficha):
    return t[:i] + ficha + t[i + 1:]


# el del ep. 007
def minimax(t, turno):
    global visitados
    visitados += 1
    g = ganador(t)
    if g or " " not in t:
        return {"X": 1, "O": -1, None: 0}[g]
    valores = [minimax(poner(t, i, turno), "O" if turno == "X" else "X")
               for i in range(9) if t[i] == " "]
    return max(valores) if turno == "X" else min(valores)


# alfa: lo mejor que ya tienen asegurado las equis; beta: lo mejor que ya tienen los círculos
def alfa_beta(t, turno, alfa=-inf, beta=inf):
    global visitados
    visitados += 1
    g = ganador(t)
    if g == "X":
        return 1
    if g == "O":
        return -1
    if " " not in t:
        return 0
    if turno == "X":
        mejor = -inf
        for i in ORDEN:
            if t[i] != " ":
                continue
            mejor = max(mejor, alfa_beta(poner(t, i, "X"), "O", alfa, beta))
            alfa = max(alfa, mejor)
            if alfa >= beta:
                break
        return mejor
    mejor = inf
    for i in ORDEN:
        if t[i] != " ":
            continue
        mejor = min(mejor, alfa_beta(poner(t, i, "O"), "X", alfa, beta))
        beta = min(beta, mejor)
        if alfa >= beta:
            break
    return mejor


# cuántos tableros mira una función desde el tablero vacío
def cuenta(funcion, orden=ORDEN):
    global visitados, ORDEN
    antes, ORDEN, visitados = ORDEN, orden, 0
    valor = funcion(" " * 9, "X")
    ORDEN = antes
    return valor, visitados


# todos los tableros a los que se puede llegar jugando
def alcanzables(t=" " * 9, turno="X", vistos=None):
    vistos = {} if vistos is None else vistos
    if t not in vistos:
        vistos[t] = turno
        if not ganador(t):
            for i in range(9):
                if t[i] == " ":
                    alcanzables(poner(t, i, turno), "O" if turno == "X" else "X", vistos)
    return vistos


# un árbol chico, con números en las hojas: arriba el máximo, abajo el mínimo
def hojas_miradas(ramas):
    alfa, miradas = -inf, 0
    for rama in ramas:
        beta = inf
        for hoja in rama:
            miradas += 1
            beta = min(beta, hoja)
            if alfa >= beta:
                break
        alfa = max(alfa, beta)
    return alfa, miradas


if __name__ == "__main__":
    print("minimax         ", cuenta(minimax))
    print("en orden        ", cuenta(alfa_beta, range(9)))
    print("centro primero  ", cuenta(alfa_beta))
    print("lados primero   ", cuenta(alfa_beta, (1, 3, 5, 7, 0, 2, 6, 8, 4)))

    print("árbol chico     ", hojas_miradas([[4, 7, 5], [2, 9, 6], [8, 3, 1]]))
    print("en otro orden   ", hojas_miradas([[2, 9, 6], [8, 3, 1], [4, 7, 5]]))
    print("pausa activa    ", hojas_miradas([[6, 9, 8], [5, 7, 10], [9, 2, 4]]))

    tableros = alcanzables()
    distintos = sum(minimax(t, turno) != alfa_beta(t, turno) for t, turno in tableros.items())
    print(len(tableros), "tableros distintos; diferencias:", distintos)
