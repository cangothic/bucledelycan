# ep. 007 · Minimax: una máquina que nunca pierde al tres en raya
# el tablero es un texto de nueve letras: "X", "O" o " "; las casillas van de 0 a 8

LINEAS = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
          (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))


def ganador(t):
    for a, b, c in LINEAS:
        if t[a] != " " and t[a] == t[b] == t[c]:
            return t[a]
    return None


def libres(t):
    return [i for i in range(9) if t[i] == " "]


def poner(t, i, ficha):
    return t[:i] + ficha + t[i + 1:]


def otro(turno):
    return "O" if turno == "X" else "X"


visitados = 0


# la nota de un tablero, vista desde las equis: 1 gana, 0 empata, -1 pierde
def minimax(t, turno):
    global visitados
    visitados += 1
    g = ganador(t)
    if g == "X":
        return 1
    if g == "O":
        return -1
    if " " not in t:
        return 0
    valores = [minimax(poner(t, i, turno), otro(turno))
               for i in libres(t)]
    return max(valores) if turno == "X" else min(valores)


def mejor_jugada(t, turno):
    signo = 1 if turno == "X" else -1
    return max(libres(t), key=lambda i: signo *
               minimax(poner(t, i, turno), otro(turno)))


# la máquina contra todas las respuestas posibles de su rival
def contra_todo(yo, jugada=mejor_jugada):
    cuenta = {"X": 0, "O": 0, None: 0}

    def jugar(t, turno):
        g = ganador(t)
        if g or " " not in t:
            cuenta[g] += 1
        elif turno == yo:
            i = jugada(t, turno)
            jugar(poner(t, i, turno), otro(turno))
        else:
            for i in libres(t):
                jugar(poner(t, i, turno), otro(turno))

    jugar(" " * 9, "X")
    return cuenta


def dibujar(t):
    return "\n".join(" ".join(t[i:i + 3].replace(" ", "·")) for i in (0, 3, 6))


if __name__ == "__main__":
    print("valor del tablero vacío:", minimax(" " * 9, "X"))
    print("tableros visitados:", visitados)

    print("empezando:", contra_todo("X"))
    print("de segunda:", contra_todo("O"))

    # una partida: las equis abren en la casilla 0 y amenazan la fila de arriba
    t = " " * 9
    for i in (0, 1):
        t = poner(t, i, "X")
        t = poner(t, mejor_jugada(t, "O"), "O")
        print(dibujar(t), "\n")
