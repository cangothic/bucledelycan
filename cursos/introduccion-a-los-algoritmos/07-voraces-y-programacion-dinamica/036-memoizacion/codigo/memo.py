# ep. 036 · Memoización
# No calcules dos veces lo mismo.
from functools import cache

memo = {}  # lo ya calculado: memo[n] es fib(n)
llamadas = 0  # cuántas veces se llama a fib_memo


def fib_memo(n):
    global llamadas
    llamadas += 1
    if n in memo:
        return memo[n]  # ya estaba: no se calcula nada
    if n < 2:
        resultado = n
    else:
        resultado = fib_memo(n - 1) + fib_memo(n - 2)
    memo[n] = resultado  # se guarda antes de devolverlo
    return resultado


@cache  # el diccionario, por fuera
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


BRITANICAS = (1, 3, 6, 12, 24, 30)  # tupla: cache pide hashables


@cache
def exacto(monto, monedas):
    if monto == 0:
        return 0
    return 1 + min(exacto(monto - m, monedas)
                   for m in monedas if m <= monto)


if __name__ == "__main__":
    print(fib_memo(30), llamadas)
    print(fib(100))
    print(exacto(48, BRITANICAS))

    assert (llamadas, len(memo)) == (59, 31)  # 31 cálculos
    assert fib(30) == memo[30] == 832040
    assert exacto(48, BRITANICAS) == 2
    assert exacto.cache_info().misses == 49  # del 0 al 48
