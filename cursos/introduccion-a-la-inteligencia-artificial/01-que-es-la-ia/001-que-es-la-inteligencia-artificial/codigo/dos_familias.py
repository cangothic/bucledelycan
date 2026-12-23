# ep. 001 · Las dos familias de la inteligencia artificial, con el mismo problema: ¿es spam?
import re

SOSPECHOSAS = {"gratis", "premio", "gana", "urgente"}


def palabras(mensaje):
    return re.findall(r"\w+", mensaje.lower())


# familia 1: la regla la escribe una persona
def es_spam_reglas(mensaje):
    return any(p in SOSPECHOSAS for p in palabras(mensaje))


# familia 2: la regla (la tabla de puntos) sale de contar ejemplos
def aprender(ejemplos):
    puntos = {}
    for mensaje, es_spam in ejemplos:
        for p in palabras(mensaje):
            puntos[p] = puntos.get(p, 0) + (1 if es_spam else -1)
    return puntos


def es_spam_aprendido(mensaje, puntos):
    return sum(puntos.get(p, 0) for p in palabras(mensaje)) > 0


# los doce ejemplos: el mensaje y si es spam
EJEMPLOS = [
    ("Ganaste un premio. Haz clic aquí.", True),
    ("Oferta gratis solo por hoy: haz clic.", True),
    ("Felicidades, ganaste un viaje gratis.", True),
    ("Último aviso: reclama tu premio hoy.", True),
    ("Gana dinero fácil desde casa.", True),
    ("Urgente: confirma tu cuenta y gana un premio.", True),
    ("Hola, ¿comemos hoy en casa?", False),
    ("Te mando el reporte mañana.", False),
    ("El estacionamiento es gratis el domingo.", False),
    ("Urgente: se canceló la junta de hoy.", False),
    ("¿Quién gana el partido de hoy?", False),
    ("Feliz cumpleaños, hija. Te quiero.", False),
]
NUEVOS = [
    ("Reclama tu premio gratis: haz clic aquí.", True),
    ("Mamá, la entrada al museo es gratis el domingo.", False),
    ("G4NA DIN3RO F4CIL", True),
    ("Te compré un regalo.", False),
]

if __name__ == "__main__":
    puntos = aprender(EJEMPLOS)
    for nombre, lista in (("ejemplos", EJEMPLOS), ("nuevos", NUEVOS)):
        reglas = sum(es_spam_reglas(m) == e for m, e in lista)
        aprendido = sum(es_spam_aprendido(m, puntos) == e for m, e in lista)
        print(f"{nombre}: reglas {reglas} de {len(lista)} · aprendido {aprendido} de {len(lista)}")
    print("Te compré un regalo. →", es_spam_aprendido("Te compré un regalo.", puntos))

    assert len(puntos) == 48
    assert [puntos[p] for p in ("premio", "clic", "gratis", "el", "un")] == [3, 2, 1, -4, 3]
    # la pausa activa: tres mensajes normales más con «un» y el regalo pasa, sin tocar el programa
    mas = [(m, False) for m in ("¿Me prestas un cargador?", "Hay un pastel en la cocina.", "Llego en un rato.")]
    assert aprender(EJEMPLOS + mas)["un"] == 0
    assert not es_spam_aprendido("Te compré un regalo.", aprender(EJEMPLOS + mas))
