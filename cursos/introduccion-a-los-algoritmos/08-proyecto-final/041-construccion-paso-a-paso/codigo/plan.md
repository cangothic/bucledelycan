# Plan del proyecto: resolvedor de Sudoku

## 1. Qué entra y qué sale

- Entra: un tablero incompleto.
- Sale: el tablero resuelto, o un aviso si no tiene solución.
- Un ejemplo: el del video, con 30 pistas y 51 vacías.

## 2. Qué estructuras de datos y por qué

- Una lista de 9 listas, una por fila; el 0 es una casilla
  vacía. Así, tablero[f][c] es O(1).

## 3. Pseudocódigo de la parte principal

- encontrar_vacia: la primera casilla con 0, o None.
- es_valido: ¿el número puede ir ahí sin romper las reglas?
- resolver, el backtracking:

      SI no hay casillas vacías: resuelto
      PARA CADA número del 1 al 9:
          SI es válido: ponlo y resuelve el resto
              SI el resto se resolvió: listo
              SI NO: borra el número y prueba el siguiente

## 4. El Big O que esperas

- Exponencial en el peor caso: O(9^v), con v casillas vacías.
