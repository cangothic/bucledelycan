# especial · El bucle que acelera la historia
# Exponencial contra hipérbola: cuándo una curva llega al infinito en una fecha exacta.
# Solo usa la biblioteca estándar.


def eras(primera, factor, cuantas):
    """Cada era dura `factor` veces menos que la anterior. Devuelve las duraciones (en años)."""
    duraciones = []
    d = primera
    for _ in range(cuantas):
        duraciones.append(d)
        d = d / factor
    return duraciones


def legible(anios):
    """Pasa una duración en años a la unidad más cómoda."""
    segundos = anios * 365.25 * 24 * 3600
    for nombre, s in [('años', 365.25 * 24 * 3600), ('días', 24 * 3600), ('horas', 3600), ('minutos', 60)]:
        if segundos >= s:
            return f'{segundos / s:.1f} {nombre}'
    return f'{segundos:.1f} segundos'


# 1. La cuenta del profe: cada era dura la mitad que la anterior
d = eras(10_000, 2, 40)
for n in [1, 2, 3, 10, 20, 28, 34]:
    print(f'era {n}: {legible(d[n - 1])}')
print('todas juntas:', round(sum(d)), 'años')            # tiende a 10.000 × 2 = 20.000
print('con factor 3 (Panov):', round(sum(eras(10_000, 3, 40))), 'años')   # 10.000 × 3/2 = 15.000


# 2. La fórmula de von Foerster (Science, 1960): población = C / (T − t)^0,99
def von_foerster(anio):
    return 1.79e11 / (2026.87 - anio) ** 0.99


for anio in [1804, 1927, 1960, 1974, 2000, 2022, 2026]:
    print(anio, f'{von_foerster(anio) / 1e9:.1f} mil millones')


# 3. Tiempo de duplicación: fijo en una exponencial; la mitad cada vez en una hipérbola
def duplicaciones(poblacion, desde, hasta, paso=0.01):
    """Años en que la población se duplica, recorriendo el tiempo de `paso` en `paso`."""
    meta = 2 * poblacion(desde)
    anios = []
    t = desde
    while t < hasta:
        if poblacion(t) >= meta:
            anios.append(round(t, 1))
            meta *= 2
        t += paso
    return anios


def intervalos(anios, desde):
    """Cuántos años tardó cada duplicación."""
    previos = [desde] + anios[:-1]
    return [round(b - a, 1) for a, b in zip(previos, anios)]


exponencial = lambda t: 3e9 * 2 ** ((t - 1960) / 35)     # se duplica cada 35 años, siempre
print('exponencial:', intervalos(duplicaciones(exponencial, 1960, 2100), 1960))
print('hipérbola:  ', intervalos(duplicaciones(von_foerster, 1960, 2026.86), 1960)[:6])
real = [1804, 1927, 1974, 2022]   # ONU: mil, dos mil, cuatro mil y ocho mil millones
print('real:       ', [b - a for a, b in zip(real, real[1:])])


# 4. La curva en S: un bucle que refuerza (r) y uno que frena (el límite K)
def logistica(n, r, K, anios):
    serie = [n]
    for _ in range(anios):
        n = n + r * n * (1 - n / K)
        serie.append(n)
    return serie


s = logistica(1, 0.5, 100, 30)
print('curva en S:', [round(x) for x in s[::3]])
