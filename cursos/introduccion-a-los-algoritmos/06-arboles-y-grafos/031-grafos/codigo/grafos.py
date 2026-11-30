# ep. 031 · Grafos
# Una red como diccionario de conjuntos y los puentes de Euler.


def agregar_amistad(amigos, a, b):
    # la amistad va en los dos sentidos: se guarda dos veces
    amigos.setdefault(a, set()).add(b)
    amigos.setdefault(b, set()).add(a)


def contar_grados(puentes):
    grado = {}
    for x, y in puentes:  # cada puente toca dos zonas
        grado[x] = grado.get(x, 0) + 1
        grado[y] = grado.get(y, 0) + 1
    return grado


def paseo_posible(grado):
    # Euler: solo si hay 0 o 2 zonas de grado impar
    impares = [z for z, g in grado.items() if g % 2 == 1]
    return len(impares) in (0, 2)


if __name__ == "__main__":
    amigos = {}  # cada persona, con el conjunto de sus amigos
    agregar_amistad(amigos, "Ana", "Beto")
    agregar_amistad(amigos, "Ana", "Caro")
    agregar_amistad(amigos, "Beto", "Dani")
    agregar_amistad(amigos, "Caro", "Dani")
    agregar_amistad(amigos, "Dani", "Eli")
    print("grado de Ana:", len(amigos["Ana"]))

    # Königsberg: A es la isla; B, C y D, las otras zonas
    puentes = [("A", "B"), ("A", "B"), ("A", "C"), ("A", "C"),
               ("A", "D"), ("B", "D"), ("C", "D")]
    grado = contar_grados(puentes)
    print(grado)
    print("¿paseo posible?", paseo_posible(grado))

    assert grado == {"A": 5, "B": 3, "C": 3, "D": 3}
    assert not paseo_posible(grado)
