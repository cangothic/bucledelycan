# // ep. 039 · Subsecuencia común más larga (LCS) en Python: cómo sabe tu editor qué cambió

**Curso:** [Introducción a los Algoritmos](../../) · **Módulo 7 — Algoritmos voraces y programación dinámica** · estreno el 16 jul 2027

«Algoritmo» y «logaritmo» tienen las mismas letras, en casi el mismo orden. ¿Qué tienen en común, exactamente? Esa misma pregunta es la que responde tu editor cada vez que te marca qué cambió entre dos versiones de un archivo. Hoy resuelves en Python, con programación dinámica, la subsecuencia común más larga (LCS, por sus siglas en inglés), la idea que está detrás de las comparaciones de texto. Con este video cerramos el módulo 7.

| Archivo | Qué es |
| --- | --- |
| [codigo/lcs.py](codigo/lcs.py) | El código del video. Ejecútalo con `python codigo/lcs.py` |

## Fuentes

- J. W. Hunt y M. D. McIlroy, «An Algorithm for Differential File Comparison», Bell Laboratories, Computing Science Technical Report n.º 41, julio de 1976 (el diff de Unix, que busca la subsecuencia común más larga entre las líneas): https://mcilroy.cs.dartmouth.edu/diff.pdf
- Eugene W. Myers, «An O(ND) Difference Algorithm and Its Variations», Algorithmica 1, 251–266 (1986): https://doi.org/10.1007/BF01840446
- Documentación de git, git diff: el algoritmo por defecto es el de Myers: https://git-scm.com/docs/git-diff
- Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest y Clifford Stein, Introduction to Algorithms, 4.ª edición, sección 14.4 (la tabla de la LCS y su reconstrucción): https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/
