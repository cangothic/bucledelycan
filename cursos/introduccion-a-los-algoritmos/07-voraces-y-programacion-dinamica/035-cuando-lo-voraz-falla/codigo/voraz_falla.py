# ep. 035 · Cuando lo voraz falla
# La regla rápida contra la exacta, monto por monto.
from functools import cache

BRITANICAS = (1, 3, 6, 12, 24, 30)  # en peniques, antes de 1971


def voraz(monto, monedas):  # la función cambio del ep. 034
    entregadas = []
    for moneda in sorted(monedas, reverse=True):  # de mayor a menor
        while moneda <= monto:  # mientras quepa
            entregadas.append(moneda)
            monto -= moneda
    return entregadas


llamadas = 0  # cuántas veces se llama a exacto


def exacto(monto, monedas):
    global llamadas
    llamadas += 1
    if monto == 0:
        return 0  # pagar cero cuesta cero monedas
    return 1 + min(exacto(monto - m, monedas)
                   for m in monedas if m <= monto)


def comprobar(monedas):
    fallos = []
    for monto in range(1, 101):
        if len(voraz(monto, monedas)) != exacto(monto, monedas):
            print(monto, end=" ")  # aquí el voraz da de más
            fallos.append(monto)
    return fallos


if __name__ == "__main__":
    exacto(30, BRITANICAS)
    print("llamadas para 30:", llamadas)

    # sin la línea que sigue, la comprobación no termina
    exacto = cache(exacto)  # es el @cache del ep. 036
    fallos = comprobar(BRITANICAS)
    print()
    assert fallos == [*range(48, 54), *range(78, 84)]
    assert comprobar((1, 2, 5, 10, 20)) == []  # no imprime nada

    raras = (1, 5, 6, 9)  # la pausa activa: 11
    assert (len(voraz(11, raras)), exacto(11, raras)) == (3, 2)
