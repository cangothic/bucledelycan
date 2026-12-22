# ep. 034 · Algoritmos voraces
# Elegir lo mejor del momento y nunca mirar atrás.


def cambio(monto, monedas):
    entregadas = []
    for moneda in sorted(monedas, reverse=True):  # de mayor a menor
        while moneda <= monto:  # mientras quepa
            entregadas.append(moneda)
            monto -= moneda
    return entregadas


def agenda(reuniones):
    # cada reunión es (inicio, fin): primero, la que termina antes
    ordenadas = sorted(reuniones, key=lambda r: r[1])
    elegidas = []
    fin_anterior = float("-inf")  # todavía no hay ninguna elegida
    for inicio, fin in ordenadas:
        if inicio >= fin_anterior:  # no choca con la última elegida
            elegidas.append((inicio, fin))
            fin_anterior = fin
    return elegidas


if __name__ == "__main__":
    monedas = [1, 2, 5, 10, 20]
    print(cambio(87, monedas))

    # los dos contraejemplos: con las otras reglas ibas a una sola
    print(agenda([(0, 10), (1, 2), (3, 4)]))
    print(agenda([(1, 5), (6, 10), (4, 7)]))

    assert cambio(87, monedas) == [20, 20, 20, 20, 5, 2]
    assert len(cambio(99, monedas)) == 8  # la pausa activa
    assert agenda([(0, 10), (1, 2), (3, 4)]) == [(1, 2), (3, 4)]
    assert agenda([(1, 5), (6, 10), (4, 7)]) == [(1, 5), (6, 10)]
