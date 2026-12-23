# // ep. 008 · Poda alfa-beta en Python: la misma respuesta que minimax con 75 veces menos trabajo

**Curso:** [Introducción a la Inteligencia Artificial](../../) · **Módulo 2 — Agentes que buscan y juegan** · estreno el 9 mar 2027

Para decidir su primera jugada, la máquina del video pasado revisó 549.946 tableros. Hoy decide exactamente lo mismo revisando 18.297. ¿Cómo sabes que una jugada es mala sin terminar de mirarla?

| Archivo | Qué es |
| --- | --- |
| [codigo/alfa_beta.py](codigo/alfa_beta.py) | El código del video. Ejecútalo con `python codigo/alfa_beta.py` |

## Fuentes

- Conteos del tres en raya: calculados con alfa_beta.py. Los árboles de ejemplo son inventados
- D. E. Knuth y R. W. Moore, «An Analysis of Alpha-Beta Pruning», Artificial Intelligence 6(4), 293–326, 1975: https://doi.org/10.1016/0004-3702(75)90019-3
- C. E. Shannon, «Programming a Computer for Playing Chess», Philosophical Magazine 41(314), 1950: https://doi.org/10.1080/14786445008521796
- M. Campbell, A. J. Hoane y F. Hsu, «Deep Blue», Artificial Intelligence 134, 57–83, 2002: https://doi.org/10.1016/S0004-3702(01)00129-1
- D. Silver y otros, «Mastering the game of Go with deep neural networks and tree search», Nature 529, 484–489, 2016: https://doi.org/10.1038/nature16961
