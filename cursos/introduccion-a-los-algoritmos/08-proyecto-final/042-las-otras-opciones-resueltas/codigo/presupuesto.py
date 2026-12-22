# ep. 042 · Optimizador de compras (opción 4 del proyecto final)
# La mochila del ep. 038 con otros nombres: el presupuesto es la
# mochila; el precio, el peso; y las ganas, el valor.

# cada producto: nombre, precio en pesos y ganas (de 1 a 10)
PRODUCTOS = [("audífonos", 120_000, 8), ("libro", 85_000, 7),
             ("videojuego", 180_000, 9), ("tenis", 150_000, 6),
             ("teclado", 95_000, 5), ("mouse", 45_000, 3),
             ("camiseta", 40_000, 2), ("concierto", 110_000, 8),
             ("reloj", 70_000, 4), ("lámpara", 35_000, 2)]
PRESUPUESTO = 300_000


# la dinamica del ep. 038; también devuelve cuántas casillas llenó
def mejor_compra(productos, presupuesto):
    n = len(productos)
    # t[i][p]: lo mejor con los primeros i productos y p de dinero
    t = [[0] * (presupuesto + 1) for _ in range(n + 1)]
    for i, (nombre, precio, ganas) in enumerate(productos, 1):
        for p in range(presupuesto + 1):
            t[i][p] = t[i - 1][p]  # no comprarlo
            if precio <= p:  # comprarlo, si alcanza
                t[i][p] = max(t[i][p], ganas + t[i - 1][p - precio])
    # reconstrucción desde la esquina, hacia arriba
    compra, p = [], presupuesto
    for i in range(n, 0, -1):
        if t[i][p] != t[i - 1][p]:  # cambió: ese producto entró
            nombre, precio, ganas = productos[i - 1]
            compra.append(nombre)
            p -= precio
    casillas = (n + 1) * (presupuesto + 1)
    return t[n][presupuesto], compra[::-1], casillas


# la tabla crece con el número del presupuesto: mejor, en miles
def en_miles(productos):
    assert all(precio % 1000 == 0 for _, precio, _ in productos)
    return [(nombre, precio // 1000, ganas)
            for nombre, precio, ganas in productos]


if __name__ == "__main__":
    ganas, compra, casillas = mejor_compra(PRODUCTOS, PRESUPUESTO)
    print("en pesos:", ", ".join(compra), "·", ganas, "de ganas")
    print(casillas, "casillas")

    miles = en_miles(PRODUCTOS)
    ganas_m, compra_m, pocas = mejor_compra(
        miles, PRESUPUESTO // 1000)
    print("en miles:", ", ".join(compra_m), "·", ganas_m, "de ganas")
    print(pocas, "casillas,", round(casillas / pocas), "veces menos")

    precios = {nombre: precio for nombre, precio, _ in PRODUCTOS}
    gasto = sum(precios[nombre] for nombre in compra)
    print("gastas", gasto, "de", PRESUPUESTO)

    # lo que dice el video y los casos límite
    assert compra == ["libro", "concierto", "reloj", "lámpara"]
    assert (ganas_m, compra_m) == (ganas, compra) and ganas == 21
    assert casillas == 11 * 300_001 == 3_300_011
    assert pocas == 11 * 301 == 3_311
    assert mejor_compra(miles, 0)[:2] == (0, [])
    assert mejor_compra([], 100)[:2] == (0, [])
    assert mejor_compra([("caro", 500, 9)], 100)[:2] == (0, [])
    justo = mejor_compra([("justo", 100, 9)], 100)
    assert justo[:2] == (9, ["justo"])
