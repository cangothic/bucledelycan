# // ep. 037 · Programación dinámica en Python: tabulación, de abajo hacia arriba

**Curso:** [Introducción a los Algoritmos](../../) · **Módulo 7 — Algoritmos voraces y programación dinámica** · estreno el 2 jul 2027

Fibonacci de cinco mil, con la línea mágica del video pasado (@cache): RecursionError. Sin recursión, Fibonacci de diez mil, un número de 2.090 cifras, en unos dos milisegundos. Mismo problema, otra forma de resolverlo. Hoy vas a aprender la otra forma de la programación dinámica: en vez de bajar con recursión y recordar, llenas una tabla de abajo hacia arriba. Se llama tabulación.

| Archivo | Qué es |
| --- | --- |
| [codigo/tabulacion.py](codigo/tabulacion.py) | El código del video. Ejecútalo con `python codigo/tabulacion.py` |

## Fuentes

- Documentación de Python, functools.cache: https://docs.python.org/es/3/library/functools.html#functools.cache
- Documentación de Python, sys.getrecursionlimit() (el límite de la pila de llamadas): https://docs.python.org/es/3/library/sys.html#sys.getrecursionlimit
- Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest y Clifford Stein, Introduction to Algorithms, 4.ª edición, cap. 14 (programación dinámica: de arriba hacia abajo y de abajo hacia arriba): https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/
