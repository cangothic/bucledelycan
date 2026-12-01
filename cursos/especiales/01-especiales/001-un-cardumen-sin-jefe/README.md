# // especial · Un cardumen sin jefe

**Curso:** [Especiales](../../) · **Especiales** · [▶ ver el video](https://youtu.be/lh3AFBvoPu4)

Decenas de peces giran casi al mismo tiempo. ¿Quién decide a dónde van? Nadie. En este video programamos un cardumen en Python con tres reglas y sin ningún jefe: separación, alineación y cohesión, los boids de Craig Reynolds (1987). Cada pez solo mira a sus vecinos, y el cardumen aparece solo. Después le sumamos la corriente del río y un tiburón, y vemos por qué con 500 peces la simulación se arrastra y cómo una rejilla lo arregla.

| Archivo | Qué es |
| --- | --- |
| [codigo/cardumen.py](codigo/cardumen.py) | El código del video. Ejecútalo con `python codigo/cardumen.py` |

## Fuentes

- Craig W. Reynolds, «Flocks, Herds, and Schools: A Distributed Behavioral Model», SIGGRAPH '87, Computer Graphics 21(4), 1987.
- Craig Reynolds, «Boids»: red3d.com/cwr/boids
- Craig Reynolds, «Steering Behaviors For Autonomous Characters», Game Developers Conference, 1999.
- Daniel Shiffman, The Nature of Code, capítulo «Autonomous Agents»: natureofcode.com
