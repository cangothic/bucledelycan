# // ep. 006 · Algoritmo A* (A estrella) en Python: la búsqueda que sabe hacia dónde mirar

**Curso:** [Introducción a la Inteligencia Artificial](../../) · **Módulo 2 — Agentes que buscan y juegan** · estreno el 23 feb 2027

Le pides una ruta a la app de mapas y en un segundo la tienes, en una ciudad con miles y miles de esquinas. Si buscara a ciegas, revisaría media ciudad. ¿Cómo sabe hacia dónde mirar, si todavía no conoce el camino?

| Archivo | Qué es |
| --- | --- |
| [codigo/a_estrella.py](codigo/a_estrella.py) | El código del video. Ejecútalo con `python codigo/a_estrella.py` |
| [codigo/jarras.py](codigo/jarras.py) | El código del video. Ejecútalo con `python codigo/jarras.py` |
| [codigo/mapa.py](codigo/mapa.py) | El código del video. Ejecútalo con `python codigo/mapa.py` |

## Fuentes

- Mapa del ejemplo: inventado para el episodio
- P. E. Hart, N. J. Nilsson y B. Raphael, «A Formal Basis for the Heuristic Determination of Minimum Cost Paths», IEEE Transactions on Systems Science and Cybernetics 4(2), 100–107, 1968: https://doi.org/10.1109/TSSC.1968.300136
- Stuart Russell y Peter Norvig, Inteligencia artificial: un enfoque moderno, capítulo sobre búsqueda informada
- Conteos del mapa y de los rompecabezas: calculados con el código del episodio
- Documentación de Python, heapq: https://docs.python.org/es/3/library/heapq.html
