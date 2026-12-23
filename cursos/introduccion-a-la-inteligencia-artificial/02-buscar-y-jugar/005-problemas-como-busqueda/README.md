# // ep. 005 · Resuelve el rompecabezas de 8 piezas en Python: búsqueda en anchura (BFS) desde cero

**Curso:** [Introducción a la Inteligencia Artificial](../../) · **Módulo 2 — Agentes que buscan y juegan** · estreno el 16 feb 2027

El rompecabezas de ocho piezas: ocho fichas, un hueco, y lo único que puedes hacer es deslizar una ficha hacia el hueco. No existe una posición más difícil que la del video: se arma en 31 movimientos, y ni uno menos. ¿Cómo puede alguien estar seguro de que no hay un camino de 30?

| Archivo | Qué es |
| --- | --- |
| [codigo/rompecabezas.py](codigo/rompecabezas.py) | El código del video. Ejecútalo con `python codigo/rompecabezas.py` |

## Fuentes

- Stuart Russell y Peter Norvig, Inteligencia artificial: un enfoque moderno, capítulo sobre resolver problemas mediante búsqueda
- Conteos del rompecabezas de 8 piezas (181.440 tableros, 31 movimientos, 65.923): calculados con rompecabezas.py
- W. W. Johnson y W. E. Story, «Notes on the "15" Puzzle», American Journal of Mathematics 2(4), 1879 (por qué solo se alcanza la mitad de las colocaciones): https://doi.org/10.2307/2369492
- Cuentas del rompecabezas de 15 piezas: aritmética, con un millón de estados por segundo y 8 bytes por estado
- Documentación de Python, collections.deque: https://docs.python.org/es/3/library/collections.html#collections.deque
