# ep. 032 · BFS y DFS
# Explorar una red: por anillos (BFS) o hasta el fondo (DFS).
from collections import deque

red = {
    "Ana": {"Beto", "Caro"},
    "Beto": {"Ana", "Dani"},
    "Caro": {"Ana", "Dani"},
    "Dani": {"Beto", "Caro", "Eli"},
    "Eli": {"Dani"},
}


def bfs(grafo, inicio):
    distancia = {inicio: 0}  # también sirve de visitados
    previo = {inicio: None}  # de quién vino cada uno
    cola = deque([inicio])
    while cola:
        actual = cola.popleft()  # sale el primero
        for vecino in grafo[actual]:
            if vecino not in distancia:  # se marca al meterlo
                distancia[vecino] = distancia[actual] + 1
                previo[vecino] = actual
                cola.append(vecino)  # entra al final
    return distancia, previo


def camino(previo, destino):
    ruta = []
    while destino is not None:  # el inicio no tiene previo
        ruta.append(destino)
        destino = previo[destino]
    return ruta[::-1]  # volteada: del inicio al destino


def dfs(grafo, actual, visitados):
    visitados.add(actual)
    for vecino in grafo[actual]:
        if vecino not in visitados:
            dfs(grafo, vecino, visitados)  # hasta el fondo


if __name__ == "__main__":
    distancia, previo = bfs(red, "Ana")
    for nombre in sorted(distancia):
        print(nombre, distancia[nombre])
    ruta = camino(previo, "Eli")
    print(" → ".join(ruta))
    assert distancia == {"Ana": 0, "Beto": 1, "Caro": 1,
                         "Dani": 2, "Eli": 3}
    assert ruta in (["Ana", "Beto", "Dani", "Eli"],
                    ["Ana", "Caro", "Dani", "Eli"])  # los dos miden 3

    visitados = set()
    dfs(red, "Ana", visitados)
    print("dfs llega a", len(visitados), "de", len(red))
    assert visitados == set(red)

    desde_eli, _ = bfs(red, "Eli")  # la pausa activa
    assert desde_eli == {"Eli": 0, "Dani": 1, "Beto": 2,
                         "Caro": 2, "Ana": 3}
