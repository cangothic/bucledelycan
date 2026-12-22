# // ep. 036 · Programación dinámica en Python: memoización, o no calcular dos veces lo mismo

**Curso:** [Introducción a los Algoritmos](../../) · **Módulo 7 — Algoritmos voraces y programación dinámica** · estreno el 25 jun 2027

¿Te acuerdas de Fibonacci de cuarenta? Casi cincuenta segundos. Le agrego una sola línea, arriba de la función, y tarda menos de un milisegundo. Y Fibonacci de cien, que tardaba millones de años: instantáneo. Hoy vas a aprender la idea más sencilla, y más poderosa, de la programación dinámica: guardar lo que ya calculaste para no volver a calcularlo. Se llama memoización.

| Archivo | Qué es |
| --- | --- |
| [codigo/memo.py](codigo/memo.py) | El código del video. Ejecútalo con `python codigo/memo.py` |
| [codigo/voraz_falla.py](codigo/voraz_falla.py) | El código del video. Ejecútalo con `python codigo/voraz_falla.py` |

## Fuentes

- Richard Bellman, Eye of the Hurricane: An Autobiography, World Scientific, 1984 (p. 159, por qué eligió el nombre «programación dinámica»): https://doi.org/10.1142/0076
- Stuart Dreyfus, «Richard Bellman on the Birth of Dynamic Programming», Operations Research 50(1), 48–51, 2002 (reproduce ese pasaje): https://doi.org/10.1287/opre.50.1.48.17791
- Documentación de Python, functools.cache y functools.lru_cache: https://docs.python.org/es/3/library/functools.html#functools.cache
- Documentación de Python, glosario, «hashable»: https://docs.python.org/es/3/glossary.html#term-hashable
