# // ep. 032 · BFS y DFS en Python: búsqueda en anchura y en profundidad en una red de amigos

**Curso:** [Introducción a los Algoritmos](../../) · **Módulo 6 — Árboles y grafos** · estreno el 28 may 2027

En 2016, Facebook calculó que entre dos de sus usuarios cualesquiera hay, en promedio, unos cuatro saltos y medio: tú, un amigo, un amigo de él… ¿Cómo se calcula a cuántos saltos estás de alguien? Hoy vas a programar en Python las dos formas básicas de explorar un grafo, BFS (búsqueda en anchura) y DFS (búsqueda en profundidad), y vas a saber cuándo usar cada una.

| Archivo | Qué es |
| --- | --- |
| [codigo/exploracion.py](codigo/exploracion.py) | El código del video. Ejecútalo con `python codigo/exploracion.py` |

## Fuentes

- Facebook Research, «Three and a half degrees of separation» (4 feb 2016): distancia promedio de 4,57 saltos entre dos usuarios: https://research.facebook.com/blog/2016/2/three-and-a-half-degrees-of-separation/
- Wiki de Python, TimeComplexity: la intersección s & t de dos conjuntos cuesta O(min(len(s), len(t))): https://wiki.python.org/moin/TimeComplexity
- Documentación de Python: collections.deque: https://docs.python.org/es/3/library/collections.html#collections.deque
