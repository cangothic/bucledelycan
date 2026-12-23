# // ep. 009 · Aprendizaje por refuerzo en Python: Q-learning desde cero con un ratón en un laberinto

**Curso:** [Introducción a la Inteligencia Artificial](../../) · **Módulo 2 — Agentes que buscan y juegan** · estreno el 16 mar 2027

Suelto un ratón en un laberinto. No le doy el mapa, no le explico las reglas y ni siquiera le digo que hay un queso. Lo único que recibe es un número: diez puntos si llega al queso, menos diez si pisa la ratonera. Quinientos intentos después va directo al queso por el camino más corto. ¿Cómo se aprende algo que nadie te explicó?

| Archivo | Qué es |
| --- | --- |
| [codigo/q_learning.py](codigo/q_learning.py) | El código del video. Ejecútalo con `python codigo/q_learning.py` |

## Fuentes

- Laberinto, premios y conteos: inventados y calculados con q_learning.py (semilla 9; semillas 0 a 99 para los cien ratones)
- C. J. C. H. Watkins, «Learning from Delayed Rewards», tesis doctoral, Universidad de Cambridge, 1989
- C. J. C. H. Watkins y P. Dayan, «Q-learning», Machine Learning 8, 279–292, 1992: https://doi.org/10.1007/BF00992698
- R. S. Sutton y A. G. Barto, Reinforcement Learning: An Introduction, 2.ª edición, MIT Press, 2018 (gratis): http://incompleteideas.net/book/the-book-2nd.html
- D. Silver y otros, «Mastering the game of Go with deep neural networks and tree search», Nature 529, 2016: https://doi.org/10.1038/nature16961
