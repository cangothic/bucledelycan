# ep. 029 · Recorridos de árboles
# Preorden, inorden y postorden: el mismo árbol, tres órdenes.
import io
from contextlib import redirect_stdout


class Nodo:  # el del ep. 028
    def __init__(self, valor):
        self.valor = valor
        self.izq = None  # hijo izquierdo
        self.der = None  # hijo derecho


def insertar(nodo, valor):  # el del ep. 028
    if nodo is None:
        return Nodo(valor)  # el hueco: aquí va
    if valor < nodo.valor:
        nodo.izq = insertar(nodo.izq, valor)
    else:
        nodo.der = insertar(nodo.der, valor)
    return nodo


def preorden(nodo):
    if nodo is None:  # caso base: no hay nada
        return
    print(nodo.valor, end=" ")  # el nodo, primero
    preorden(nodo.izq)
    preorden(nodo.der)


def inorden(nodo):
    if nodo is None:
        return
    inorden(nodo.izq)
    print(nodo.valor, end=" ")  # el nodo, en medio
    inorden(nodo.der)


def postorden(nodo):
    if nodo is None:
        return
    postorden(nodo.izq)
    postorden(nodo.der)
    print(nodo.valor, end=" ")  # el nodo, al final


def lectura(recorrido, nodo):
    texto = io.StringIO()  # atrapa lo que imprime, para los assert
    with redirect_stdout(texto):
        recorrido(nodo)
    return texto.getvalue().strip()


if __name__ == "__main__":
    operacion = Nodo("*")  # (3 + 4) * 2
    operacion.izq = Nodo("+")
    operacion.izq.izq = Nodo(3)
    operacion.izq.der = Nodo(4)
    operacion.der = Nodo(2)

    for recorrido in (preorden, inorden, postorden):
        recorrido(operacion)
        print()

    abb = None  # árbol de búsqueda vacío
    for valor in [8, 3, 10, 1, 6]:
        abb = insertar(abb, valor)
    inorden(abb)
    print()

    assert lectura(preorden, operacion) == "* + 3 4 2"
    assert lectura(inorden, operacion) == "3 + 4 * 2"
    assert lectura(postorden, operacion) == "3 4 + 2 *"
    assert (3 + 4) * 2 == 14  # lo que dice el árbol
    assert 3 + 4 * 2 == 11  # el inorden, calculado como se lee
    assert lectura(inorden, abb) == "1 3 6 8 10"  # ordenados
    assert lectura(preorden, abb) == "8 3 1 6 10"  # la pausa activa
    assert lectura(postorden, abb) == "1 6 3 10 8"
