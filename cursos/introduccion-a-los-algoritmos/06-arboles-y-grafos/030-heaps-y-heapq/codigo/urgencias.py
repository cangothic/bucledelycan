# ep. 030 · Heaps y heapq
# La fila de prioridad: siempre sale el más urgente.
import heapq


def llega(sala, nombre, gravedad, orden):
    # primero la gravedad; si empatan, el que llegó antes
    heapq.heappush(sala, (gravedad, orden, nombre))


def atiende(sala):
    gravedad, orden, nombre = heapq.heappop(sala)  # el más urgente
    print("atiende a", nombre, gravedad)
    return nombre


if __name__ == "__main__":
    sala = []  # una lista vacía: la sala
    llegadas = [("Beto", 4), ("Caro", 2), ("Dani", 5), ("Eli", 2)]
    for orden, (nombre, gravedad) in enumerate(llegadas):
        llega(sala, nombre, gravedad, orden)

    atendidos = []
    while sala:
        atendidos.append(atiende(sala))
    assert atendidos == ["Caro", "Eli", "Beto", "Dani"]

    numeros = [8, 3, 10, 1, 6]
    heapq.heapify(numeros)  # convierte la lista en heap, en O(n)
    maximos = [-x for x in numeros]  # el máximo arriba: -x
    heapq.heapify(maximos)
    print(numeros[0], -maximos[0])  # el mínimo y el máximo
    assert (numeros[0], -maximos[0]) == (1, 10)
