# // ep. 035 · El problema del cambio de monedas en Python: cuándo falla el algoritmo voraz

**Curso:** [Introducción a los Algoritmos](../../) · **Módulo 7 — Algoritmos voraces y programación dinámica** · estreno el 18 jun 2027

Antes de 1971, en el Reino Unido había monedas de 1, 3, 6, 12, 24 y 30 peniques. Para dar 48, el algoritmo voraz del video pasado da 30, 12 y 6: tres monedas. Pero 24 y 24 son dos. Hoy vas a ver por qué falla el voraz, cómo encontrar la respuesta exacta cuando falla y cómo comprobar si puedes confiar en una regla voraz antes de usarla.

| Archivo | Qué es |
| --- | --- |
| [codigo/voraz_falla.py](codigo/voraz_falla.py) | El código del video. Ejecútalo con `python codigo/voraz_falla.py` |

## Fuentes

- Royal Mint Museum, «Decimalisation»: las monedas de antes del 15 de febrero de 1971, cuando un chelín eran doce peniques: https://www.royalmintmuseum.org.uk/journal/history/decimalisation/
- Royal Mint Museum, «Half-crown» (la de 30 peniques, de curso legal hasta enero de 1970): https://www.royalmintmuseum.org.uk/journal/curators-corner/half-crown
- Documentación de Python, functools.cache (la línea que hace terminar la comprobación): https://docs.python.org/es/3/library/functools.html#functools.cache
