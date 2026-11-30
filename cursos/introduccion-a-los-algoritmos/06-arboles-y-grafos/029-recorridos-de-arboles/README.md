# // ep. 029 · Recorridos de árboles binarios en Python: inorden, preorden y postorden

**Curso:** [Introducción a los Algoritmos](../../) · **Módulo 6 — Árboles y grafos** · estreno el 7 may 2027

Recorres un árbol de búsqueda en cierto orden y los números salen… ordenados: 1, 3, 6, 8, 10. Sin ningún algoritmo de ordenamiento: solo cambia el orden en que visitas los nodos. Hoy vas a conocer las tres formas clásicas de recorrer un árbol binario, preorden, inorden y postorden, y para qué sirve cada una. Spoiler: no son intercambiables.

| Archivo | Qué es |
| --- | --- |
| [codigo/recorridos.py](codigo/recorridos.py) | El código del video. Ejecútalo con `python codigo/recorridos.py` |

## Fuentes

- Jan Łukasiewicz, la notación polaca (1924): la operación escrita en preorden, × + 3 4 2: https://es.wikipedia.org/wiki/Notaci%C3%B3n_polaca
- La notación polaca inversa (el postorden, 3 4 + 2 ×), que popularizaron las calculadoras HP desde los años setenta: https://es.wikipedia.org/wiki/Notaci%C3%B3n_polaca_inversa
