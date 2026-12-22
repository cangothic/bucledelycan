# Resolvedor de Sudoku

Entra un tablero con ceros en las casillas vacías; sale
resuelto, o un aviso de que no tiene solución.

## Cómo se ejecuta

    python sudoku.py   (la versión mínima)
    python mejora.py   (primero, la casilla con menos opciones)

## Complejidad

Exponencial en el peor caso: O(9^v), con v casillas vacías.
Pero con la poda y la elección de la casilla con menos
opciones, los Sudokus normales se resuelven en milésimas.

## Casos de prueba

Con assert, al final de sudoku.py: el tablero del video, uno ya
lleno y uno sin solución.
