# ep. 036 · Memoización
# El voraz_falla.py del ep. 035, con @cache encima de exacto.
from functools import cache

BRITANICAS = (1, 3, 6, 12, 24, 30)  # una tupla, no una lista


def voraz(monto, monedas):
    entregadas = []
    for moneda in sorted(monedas, reverse=True):  # de mayor a menor
        while moneda <= monto:  # mientras quepa
            entregadas.append(moneda)
            monto -= moneda
    return entregadas


@cache  # sin esta línea, la comprobación no termina
def exacto(monto, monedas):
    if monto == 0:
        return 0
    return 1 + min(exacto(monto - m, monedas)
                   for m in monedas if m <= monto)


def comprobar(monedas):
    fallos = []
    for monto in range(1, 101):
        if len(voraz(monto, monedas)) != exacto(monto, monedas):
            print(monto, end=" ")
            fallos.append(monto)
    return fallos


if __name__ == "__main__":
    fallos = comprobar(BRITANICAS)
    print()
    assert fallos == [*range(48, 54), *range(78, 84)]
    assert exacto.cache_info().misses == 101  # la pausa activa
