# ep. 027 · Árboles
# Un nodo con una lista de hijos, y recursión para medirlo todo.


class Nodo:
    def __init__(self, nombre, tamaño=0):
        self.nombre = nombre
        self.tamaño = tamaño  # en MB; las carpetas, 0
        self.hijos = []  # una lista de flechas

    def agregar(self, hijo):
        self.hijos.append(hijo)
        return hijo  # para seguir armando desde él


inicio = Nodo("Inicio")  # la raíz: desde ella llegas a todos
documentos = inicio.agregar(Nodo("Documentos"))
documentos.agregar(Nodo("cv.pdf", 1))
documentos.agregar(Nodo("tesis.pdf", 3))
fotos = inicio.agregar(Nodo("Fotos"))
fotos.agregar(Nodo("foto1.jpg", 2))
fotos.agregar(Nodo("foto2.jpg", 2))
viajes = fotos.agregar(Nodo("Viajes"))
playa = viajes.agregar(Nodo("Playa"))
playa.agregar(Nodo("foto3.jpg", 4))
playa.agregar(Nodo("foto4.jpg", 5))
musica = inicio.agregar(Nodo("Música"))
musica.agregar(Nodo("canción.mp3", 6))


def imprimir(nodo, nivel=0):
    print("  " * nivel + nodo.nombre)  # dos espacios por nivel
    for h in nodo.hijos:
        imprimir(h, nivel + 1)


def tamaño_total(nodo):
    # sin hijos, la suma es 0: el caso base sale solo
    return nodo.tamaño + sum(tamaño_total(h) for h in nodo.hijos)


def altura(nodo):
    if not nodo.hijos:  # caso base: una hoja
        return 0
    return 1 + max(altura(h) for h in nodo.hijos)


if __name__ == "__main__":
    imprimir(inicio)
    print("tamaño de Fotos:", tamaño_total(fotos), "MB")
    print("altura:", altura(inicio))
    assert tamaño_total(fotos) == 13
    assert altura(inicio) == 4
