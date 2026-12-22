# ep. 042 · Planificador de rutas (opción 1 del proyecto final)
# Grafos + Dijkstra: el metro del ep. 033, con más estaciones.
import heapq
import sys

# diez estaciones; cada tramo, con sus minutos
TRAMOS = [("Centro", "Estadio", 12), ("Centro", "Museo", 4),
          ("Centro", "Mercado", 2), ("Mercado", "Puerto", 5),
          ("Museo", "Parque", 3), ("Parque", "Estadio", 4),
          ("Museo", "Mercado", 3), ("Puerto", "Estadio", 6),
          # hasta aquí, el metro del ep. 033; y cuatro nuevas
          ("Colegio", "Centro", 5), ("Colegio", "Museo", 3),
          ("Museo", "Plaza", 2), ("Plaza", "Parque", 4),
          ("Hospital", "Mercado", 3), ("Hospital", "Puerto", 4),
          ("Estadio", "Terminal", 7), ("Puerto", "Terminal", 9)]


# como agregar_amistad en el ep. 031: en los dos sentidos
def agregar_tramo(mapa, a, b, minutos):
    if a not in mapa:
        mapa[a] = {}
    if b not in mapa:
        mapa[b] = {}
    mapa[a][b] = minutos
    mapa[b][a] = minutos


def armar_mapa(tramos):
    mapa = {}
    for a, b, minutos in tramos:
        agregar_tramo(mapa, a, b, minutos)
    return mapa


# dijkstra y camino, iguales que en el ep. 033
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


def ruta_mas_rapida(mapa, origen, destino):
    distancia, previo = dijkstra(mapa, origen)
    if destino not in distancia:  # no hay por dónde llegar
        return None, []
    return distancia[destino], camino(previo, destino)


if __name__ == "__main__":
    # redirigida a un archivo, la salida puede no saber escribir →
    sys.stdout.reconfigure(encoding="utf-8")

    # la solución
    mapa = armar_mapa(TRAMOS)
    print(len(mapa), "estaciones,", len(TRAMOS), "tramos")
    minutos, ruta = ruta_mas_rapida(mapa, "Colegio", "Terminal")
    print("Colegio → Terminal:", minutos, "min")
    print(" → ".join(ruta))
    obvia = (mapa["Colegio"]["Centro"] + mapa["Centro"]["Estadio"]
             + mapa["Estadio"]["Terminal"])
    print("por la línea directa:", obvia, "min")
    distancia, _ = dijkstra(mapa, "Colegio")  # una sola llamada
    print("desde Colegio:", distancia)

    # el error típico: el mapa a mano, cada tramo una sola vez
    malo = {"Centro": {"Estadio": 12, "Museo": 4, "Mercado": 2},
            "Mercado": {"Puerto": 5},
            "Museo": {"Parque": 3, "Mercado": 3, "Plaza": 2},
            "Parque": {"Estadio": 4},
            "Puerto": {"Estadio": 6, "Terminal": 9},
            "Colegio": {"Centro": 5, "Museo": 3},
            "Plaza": {"Parque": 4},
            "Hospital": {"Mercado": 3, "Puerto": 4},
            "Estadio": {"Terminal": 7}}
    try:
        ruta_mas_rapida(malo, "Colegio", "Terminal")
    except KeyError as error:
        print("KeyError:", error)

    # el parche: ya no truena, pero no hay cómo volver
    malo["Terminal"] = {}
    minutos, _ = ruta_mas_rapida(malo, "Terminal", "Colegio")
    print("con el parche, Terminal → Colegio:", minutos)
    viajes = [(a, b) for a in mapa for b in mapa if a != b]
    sin_ruta = [(a, b) for a, b in viajes
                if ruta_mas_rapida(malo, a, b) == (None, [])]
    print(len(sin_ruta), "de", len(viajes), "viajes sin ruta")

    # con agregar_tramo, la misma ruta al revés
    minutos, ruta = ruta_mas_rapida(mapa, "Terminal", "Colegio")
    print("Terminal → Colegio:", minutos, "min")
    print(" → ".join(ruta))

    # la prueba: en los 90 viajes, la ida tarda lo que la vuelta
    for a, b in viajes:
        ida, vuelta = dijkstra(mapa, a)[0][b], dijkstra(mapa, b)[0][a]
        assert ida == vuelta, (a, b)
    print("ida y vuelta: pasa en los", len(viajes), "viajes")

    # lo que dice el video y los casos límite
    de_colegio = ["Colegio", "Museo", "Parque", "Estadio", "Terminal"]
    assert (minutos, ruta) == (17, de_colegio[::-1])
    assert (len(mapa), len(TRAMOS), obvia) == (10, 16, 24)
    assert (len(sin_ruta), len(viajes)) == (54, 90)
    a_mano = [(a, b, m) for a in malo for b, m in malo[a].items()]
    assert sorted(a_mano) == sorted(TRAMOS)
    quieto = ruta_mas_rapida(mapa, "Centro", "Centro")
    assert quieto == (0, ["Centro"])
    mapa["Isla"] = {}  # una estación sin tramos
    assert ruta_mas_rapida(mapa, "Centro", "Isla") == (None, [])
