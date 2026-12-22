# ep. 039 · Subsecuencia común más larga (LCS)
# Qué se quedó igual entre dos versiones, y qué cambió.


def lcs(a, b):
    # t[i][j]: la LCS de las primeras i de a y las primeras j de b
    t = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:  # la fila i: la letra i - 1
                t[i][j] = t[i - 1][j - 1] + 1
            else:
                t[i][j] = max(t[i - 1][j], t[i][j - 1])
    # reconstrucción desde la esquina
    res, i, j = [], len(a), len(b)
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            res.append(a[i - 1])  # la anota y va en diagonal
            i, j = i - 1, j - 1
        elif t[i - 1][j] >= t[i][j - 1]:  # si empatan, sube
            i -= 1
        else:
            j -= 1
    return res[::-1]  # una lista, volteada


def diff(vieja, nueva):
    salida, i, j = [], 0, 0
    for palabra in lcs(vieja, nueva):
        while vieja[i] != palabra:  # solo está en la vieja
            salida.append("-" + vieja[i])
            i += 1
        while nueva[j] != palabra:  # solo está en la nueva
            salida.append("+" + nueva[j])
            j += 1
        salida.append(palabra)  # se quedó igual
        i, j = i + 1, j + 1
    salida += ["-" + p for p in vieja[i:]]  # lo que sobra
    salida += ["+" + p for p in nueva[j:]]
    return salida


if __name__ == "__main__":
    print("".join(lcs("ALGORITMO", "LOGARITMO")),
          "".join(lcs("CASA", "CALLE")))
    vieja = "el gato duerme en la casa".split()
    nueva = "el gato negro duerme en casa".split()
    print(" ".join(diff(vieja, nueva)))

    assert lcs("ALGORITMO", "LOGARITMO") == list("LGRITMO")  # 7
    assert lcs("CASA", "CALLE") == ["C", "A"]
    assert lcs("MESA", "MISA") == list("MSA")  # la pausa activa
    assert diff(vieja, nueva) == ["el", "gato", "+negro", "duerme",
                                  "en", "-la", "casa"]
