# Plan del proyecto: buscador de palabras

## 1. Qué entra y qué sale

- Entra: un libro (sus líneas) y una palabra.
- Sale: la lista de líneas donde aparece.
- Un ejemplo: «sol» en «Hola, sol. / La luna. / ¡Sol!» → [1, 3]

## 2. Qué estructuras de datos y por qué

- Un diccionario, de palabra a lista de líneas: buscar una
  palabra no recorre el libro.

## 3. Pseudocódigo de la parte principal

    PARA CADA línea del libro, con su número:
        PARA CADA palabra de la línea, normalizada:
            agrega el número a la lista de esa palabra

## 4. El Big O que esperas

- Construir el índice: O(tamaño del libro).
- Cada búsqueda: O(1) más lo que mide la respuesta.
