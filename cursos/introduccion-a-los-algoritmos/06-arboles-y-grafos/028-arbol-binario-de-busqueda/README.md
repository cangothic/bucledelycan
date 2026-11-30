# // ep. 028 · Árbol binario de búsqueda en Python: datos que se ordenan solos al llegar

**Curso:** [Introducción a los Algoritmos](../../) · **Módulo 6 — Árboles y grafos** · estreno el 30 abr 2027

La búsqueda binaria es rapidísima, pero necesita una lista ordenada, y meter cada dato nuevo en su lugar obliga a mover a todos los que van detrás. ¿Y si los datos se ordenaran solos al llegar? Hoy construimos un árbol binario de búsqueda en Python y vemos de qué depende que sea rapidísimo… o tan lento como una lista.

| Archivo | Qué es |
| --- | --- |
| [codigo/abb.py](codigo/abb.py) | El código del video. Ejecútalo con `python codigo/abb.py` |

## Fuentes

- G. M. Adelson-Velsky y E. M. Landis, «An algorithm for the organization of information», 1962 (los árboles AVL): https://es.wikipedia.org/wiki/%C3%81rbol_AVL
- Documentación de Python, bisect (buscar e insertar en una lista ordenada): https://docs.python.org/es/3/library/bisect.html
- R. Bayer y E. McCreight, «Organization and maintenance of large ordered indexes», Acta Informatica, 1972 (los árboles B): https://doi.org/10.1007/BF00288683
- Documentación de Python, sys.setrecursionlimit(): https://docs.python.org/es/3/library/sys.html#sys.setrecursionlimit
- Documentación de Python, random.shuffle(): https://docs.python.org/es/3/library/random.html#random.shuffle
