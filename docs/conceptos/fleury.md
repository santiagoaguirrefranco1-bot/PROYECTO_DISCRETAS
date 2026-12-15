# Algoritmo de Fleury

## Propósito
Encontrar un camino o circuito euleriano: un recorrido que pasa por cada arista exactamente una vez.

## Condiciones de existencia (grafo conexo)
- Circuito euleriano: todos los vértices tienen grado par.
- Camino euleriano: exactamente 2 vértices tienen grado impar.

## Procedimiento
Se empieza en un vértice impar (si los hay) y se recorre una arista a la vez, eliminándola. Se evitan las aristas puente salvo que no haya otra opción.

## En el grafo del proyecto

| Vértice | P | A | B | C | D | E | F | V |
|---|---|---|---|---|---|---|---|---|
| Grado | 2 | 3 | 3 | 3 | 5 | 4 | 4 | 2 |

Hay 4 vértices de grado impar (A, B, C, D), así que no existe camino ni circuito euleriano.

## Por qué no resuelve el camino P–V
Busca recorrer todas las aristas, no minimizar la distancia.
