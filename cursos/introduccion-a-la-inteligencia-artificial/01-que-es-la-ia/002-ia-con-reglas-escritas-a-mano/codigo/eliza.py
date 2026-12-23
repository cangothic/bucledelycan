# ep. 002 · Un chatbot como ELIZA (1966): moldes, plantillas y una tabla. Se sale con Ctrl + C
import re

REFLEJOS = {
    "yo": "tú", "mi": "tu", "mis": "tus", "me": "te", "conmigo": "contigo",
    "soy": "eres", "estoy": "estás", "tengo": "tienes", "quiero": "quieres",
}

REGLAS = [  # se prueban en orden: gana la primera que encaja
    (r"\bestoy (.+)", "¿Desde cuándo estás {}?"),
    (r"\bquiero (.+)", "¿Para qué quieres {}?"),
    (r"\bsoy (.+)", "¿Por qué dices que eres {}?"),
    (r"\bmi (\w+)", "Cuéntame más de tu {}."),
    (r"\bporque (.+)", "¿Esa es la única razón?"),
    (r"(.*)", "Cuéntame más."),
]


def reflejar(texto):
    return " ".join(REFLEJOS.get(p, p) for p in texto.split())


def responder(frase):
    frase = frase.lower().strip(" .!¡¿?")
    for patron, plantilla in REGLAS:
        m = re.search(patron, frase)
        if m:
            return plantilla.format(reflejar(m.group(1)))


while True:
    print(responder(input("> ")))
