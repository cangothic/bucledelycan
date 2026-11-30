# ep. 028 · Árbol binario de búsqueda
# Menores a la izquierda, mayores a la derecha, en cada nodo.
import random
import sys


class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None  # hijo izquierdo: los menores
        self.der = None  # hijo derecho: los mayores


def insertar(nodo, valor):
    if nodo is None:  # encontré el hueco
        return Nodo(valor)
    if valor < nodo.valor:
        nodo.izq = insertar(nodo.izq, valor)
    else:
        nodo.der = insertar(nodo.der, valor)
    return nodo  # me devuelvo a mí mismo


def construir(datos):
    raiz = None  # árbol vacío
    for valor in datos:
        raiz = insertar(raiz, valor)  # la raíz es lo que regresa
    return raiz


def buscar(nodo, valor):
    if nodo is None:  # se acabó el camino: no está
        return False
    if valor == nodo.valor:
        return True
    if valor < nodo.valor:
        return buscar(nodo.izq, valor)
    return buscar(nodo.der, valor)


def altura(nodo):
    if nodo is None:
        return -1  # vacío: así una hoja sola mide 0
    return 1 + max(altura(nodo.izq), altura(nodo.der))


if __name__ == "__main__":
    # una escalera de 1.000 choca con el límite de recursión (1000)
    sys.setrecursionlimit(2000)
    datos = list(range(1, 1001))  # del 1 al 1.000, en orden
    en_orden = construir(datos)
    print("en orden:", altura(en_orden))
    assert altura(en_orden) == 999

    random.seed(8)  # la misma barajada en cada corrida
    random.shuffle(datos)
    barajados = construir(datos)
    print("barajados:", altura(barajados))
    assert altura(barajados) == 21
    assert buscar(barajados, 500) and not buscar(barajados, 1001)

    alturas = []
    for _ in range(20):  # otras 20 barajadas
        random.shuffle(datos)
        alturas.append(altura(construir(datos)))
    print("20 barajadas:", min(alturas), "a", max(alturas))
    assert (min(alturas), max(alturas)) == (18, 25)

    escalera = construir([1, 2, 3, 4, 5])  # la pausa activa
    assert altura(escalera) == 4
