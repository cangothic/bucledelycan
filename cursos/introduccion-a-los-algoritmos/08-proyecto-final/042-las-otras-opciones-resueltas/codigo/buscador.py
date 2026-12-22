# ep. 042 · Buscador de palabras (opción 2 del proyecto final)
# Diccionarios + ordenamiento: un libro.txt con su índice.
SIGNOS = ".,;:¡!¿?«»\"'()—-"


# la limpieza del ep. 014: minúsculas y sin signos en las orillas
def palabras(linea):
    limpias = []
    for palabra in linea.lower().split():
        palabra = palabra.strip(SIGNOS)
        if palabra:
            limpias.append(palabra)
    return limpias


def construir_indice(lineas):
    indice = {}  # palabra → lista de líneas donde aparece
    for numero, linea in enumerate(lineas, 1):
        for palabra in palabras(linea):
            if palabra not in indice:
                indice[palabra] = []
            donde = indice[palabra]
            if not donde or donde[-1] != numero:
                donde.append(numero)  # una sola vez por línea
    return indice


def buscar(indice, palabra):
    return indice.get(palabra.lower(), [])


# las palabras vacías, en un conjunto: preguntar es O(1)
VACIAS = {"el", "la", "los", "las", "un", "una", "de", "del",
          "al", "a", "y", "o", "que", "en", "es", "se", "lo",
          "le", "con", "por", "para", "no", "si", "su", "me",
          "mi", "sin", "más"}


def mas_repetidas(indice, k):
    candidatas = [p for p in indice if p not in VACIAS]
    # más líneas primero; en empate, alfabético (ep. 021)
    candidatas.sort(key=lambda p: (-len(indice[p]), p))
    return candidatas[:k]


if __name__ == "__main__":
    with open("libro.txt", encoding="utf-8") as f:
        lineas = f.read().splitlines()
    indice = construir_indice(lineas)
    print(len(lineas), "líneas,", len(indice), "distintas")
    print(buscar(indice, "lista"))
    print(buscar(indice, "Dijkstra"))
    print(mas_repetidas(indice, 4))

    # sin la limpieza, «lista.» y «lista,» no son «lista»
    sin_limpiar = [numero for numero, linea in enumerate(lineas, 1)
                   if "lista" in linea.split()]
    print("sin la limpieza:", sin_limpiar)

    assert buscar(indice, "lista") == [8, 9, 13, 14, 16]
    assert buscar(indice, "LISTA") == buscar(indice, "lista")
    assert buscar(indice, "python") == []  # no está
    assert construir_indice([]) == {}
    assert construir_indice(["hola hola, HOLA."]) == {"hola": [1]}
    assert construir_indice(["¡!", "", "  "]) == {}
