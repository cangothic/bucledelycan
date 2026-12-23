# ep. 003 · El modelo más pequeño que aprende: un solo número. Datos, modelo, error y búsqueda

# datos: cuánto dura cada audio, en minutos, y su etiqueta
duraciones = [2, 3, 3, 3, 4, 4, 4, 5, 5, 9, 4, 7, 8, 9, 10, 15, 20, 30, 40, 45]
etiquetas = ["canción"] * 10 + ["podcast"] * 10


# modelo: una regla con un hueco, el umbral
def predecir(minutos, umbral):
    return "podcast" if minutos > umbral else "canción"


# error: cuántos de los ejemplos contesta mal
def errores(umbral):
    return sum(predecir(d, umbral) != e for d, e in zip(duraciones, etiquetas))


# aprender: buscar el umbral con menos errores
mejor, menos = 0, errores(0)
for umbral in range(1, 61):
    if errores(umbral) < menos:
        mejor, menos = umbral, errores(umbral)
print(mejor, menos)

print("7 minutos →", predecir(7, mejor))
print("90 minutos →", predecir(90, mejor))

assert [errores(u) for u in range(11)] == [10, 10, 9, 6, 4, 2, 2, 3, 4, 4, 5]
assert errores(60) == 10  # la pausa activa: todo es canción
