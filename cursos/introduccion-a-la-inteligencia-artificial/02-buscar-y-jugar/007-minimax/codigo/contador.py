# ep. 007 · El jugador de lycan: cuenta los finales donde gana y elige el mejor porcentaje
from functools import cache

from minimax import contra_todo, ganador, libres, otro, poner


# cuántas partidas gana cada quien, o ninguno, desde un tablero
@cache
def finales(t, turno):
    g = ganador(t)
    if g or " " not in t:
        return {"X": int(g == "X"), "O": int(g == "O"), None: int(g is None)}
    suma = {"X": 0, "O": 0, None: 0}
    for i in libres(t):
        for quien, n in finales(poner(t, i, turno), otro(turno)).items():
            suma[quien] += n
    return suma


def porcentaje(t, i, turno):
    f = finales(poner(t, i, turno), otro(turno))
    return f[turno] / sum(f.values())


def jugada_de_lycan(t, turno):
    return max(libres(t), key=lambda i: porcentaje(t, i, turno))


if __name__ == "__main__":
    print("todas las partidas:", finales(" " * 9, "X"))

    t = "XX  O    "              # X en la esquina, O en el centro, X al lado de la primera
    for i in libres(t):
        f = finales(poner(t, i, "O"), "X")
        print(f"casilla {i}: gana {f['O']} de {sum(f.values())}, {100 * porcentaje(t, i, 'O'):.1f} %")
    print("lycan juega en la casilla", jugada_de_lycan(t, "O"))

    print("jugando segundo:", contra_todo("O", jugada_de_lycan))
    print("jugando primero:", contra_todo("X", jugada_de_lycan))
