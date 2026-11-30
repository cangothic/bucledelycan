# ep. 033 · Dijkstra
# La ruta más corta en el metro: suma minutos, no saltos.
import heapq

# cada estación, con sus vecinas y los minutos de cada tramo
metro = {"Centro": {"Estadio": 12, "Museo": 4, "Mercado": 2},
         "Mercado": {"Centro": 2, "Museo": 3, "Puerto": 5},
         "Museo": {"Centro": 4, "Mercado": 3, "Parque": 3},
         "Parque": {"Museo": 3, "Estadio": 4},
         "Puerto": {"Mercado": 5, "Estadio": 6},
         "Estadio": {"Centro": 12, "Parque": 4, "Puerto": 6}}


def dijkstra(grafo, inicio):
    distancia = {inicio: 0}  # la que no está, a infinito
    previo = {}  # de qué estación llegaste a cada una
    heap = [(0, inicio)]  # (distancia, estación)
    while heap:
        d, actual = heapq.heappop(heap)  # la más cercana
        if d > distancia[actual]:  # registro viejo
            continue
        for vecina, minutos in grafo[actual].items():
            nueva = d + minutos
            if nueva < distancia.get(vecina, float("inf")):
                distancia[vecina] = nueva
                previo[vecina] = actual
                heapq.heappush(heap, (nueva, vecina))
    return distancia, previo


def camino(previo, destino):
    ruta = [destino]
    while ruta[-1] in previo:  # el inicio no tiene previo
        ruta.append(previo[ruta[-1]])
    return ruta[::-1]  # volteada: del inicio al destino


if __name__ == "__main__":
    distancia, previo = dijkstra(metro, "Centro")
    orden = sorted(distancia, key=distancia.get)  # por minutos
    for estacion in orden[1:]:  # el primero es Centro, a 0
        print(estacion, distancia[estacion])
    ruta = camino(previo, "Estadio")
    print(" → ".join(ruta))
    assert distancia == {"Centro": 0, "Mercado": 2, "Museo": 4,
                         "Puerto": 7, "Parque": 7, "Estadio": 11}
    assert ruta == ["Centro", "Museo", "Parque", "Estadio"]

    desde_mercado, _ = dijkstra(metro, "Mercado")  # la pausa activa
    assert desde_mercado["Estadio"] == 10  # por Museo y Parque
