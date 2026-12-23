# ep. 004 · Todo son números: una imagen es una matriz, un vector, y parecerse es estar cerca
import numpy as np

# tres dígitos escritos a mano (8 × 8, de 0 a 16), del conjunto de dígitos de scikit-learn: imágenes 13, 59 y 0
tres = np.array([
    [0, 2, 9, 15, 14, 9, 3, 0],
    [0, 4, 13, 8, 9, 16, 8, 0],
    [0, 0, 0, 6, 14, 15, 3, 0],
    [0, 0, 0, 11, 14, 2, 0, 0],
    [0, 0, 0, 2, 15, 11, 0, 0],
    [0, 0, 0, 0, 2, 15, 4, 0],
    [0, 1, 5, 6, 13, 16, 6, 0],
    [0, 2, 12, 12, 13, 11, 0, 0],
])
otro_tres = np.array([
    [0, 1, 10, 15, 11, 1, 0, 0],
    [0, 3, 8, 8, 11, 12, 0, 0],
    [0, 0, 0, 5, 14, 15, 1, 0],
    [0, 0, 0, 11, 15, 2, 0, 0],
    [0, 0, 0, 4, 15, 2, 0, 0],
    [0, 0, 0, 0, 12, 10, 0, 0],
    [0, 0, 3, 4, 10, 16, 1, 0],
    [0, 0, 13, 16, 15, 10, 0, 0],
])
cero = np.array([
    [0, 0, 5, 13, 9, 1, 0, 0],
    [0, 0, 13, 15, 10, 15, 5, 0],
    [0, 3, 15, 2, 0, 11, 8, 0],
    [0, 4, 12, 0, 0, 8, 8, 0],
    [0, 5, 8, 0, 0, 9, 8, 0],
    [0, 4, 11, 0, 1, 12, 7, 0],
    [0, 2, 14, 5, 10, 12, 0, 0],
    [0, 0, 6, 13, 10, 0, 0, 0],
])

print(tres)
print("matriz:", tres.shape)

# la misma información, en una sola fila: un vector
a = tres.reshape(64)
b = otro_tres.reshape(64)
c = cero.reshape(64)
print("vector:", a.shape)
print("a - b:", (a - b)[:8], "...")

# la distancia, a mano y con NumPy
print("tres y otro tres, a mano:", round(float(np.sqrt(np.sum((a - b) ** 2))), 2))
print("tres y otro tres:", round(float(np.linalg.norm(a - b)), 2))
print("tres y cero:", round(float(np.linalg.norm(a - c)), 2))

# las 64 casillas revueltas, las dos imágenes igual: la distancia no cambia
orden = np.random.default_rng(4).permutation(64)
print("revueltos:", round(float(np.linalg.norm(a[orden] - b[orden])), 2))

# la pausa activa: el mismo tres, corrido un píxel a la derecha
corrido = np.roll(tres, 1, axis=1).reshape(64)
print("tres corrido un píxel:", round(float(np.linalg.norm(a - corrido)), 2))

assert round(float(np.linalg.norm(a - b)), 2) == round(float(np.linalg.norm(a[orden] - b[orden])), 2) == 22.25
assert round(float(np.linalg.norm(a - c)), 2) == 46.03 and round(float(np.linalg.norm(a - corrido)), 2) == 45.32
