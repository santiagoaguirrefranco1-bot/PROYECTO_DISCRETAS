Flujo maximo · MD
# Flujo máximo
 
## Propósito
Calcular cuánta cantidad (agua, datos, vehículos) se puede enviar como máximo desde un origen S hasta un destino T, sin superar la **capacidad** de cada arista.
 
## Ejemplo (red dirigida propia)
 
| Arista | Capacidad |
|---|---|
| S→A | 10 |
| S→B | 5 |
| A→B | 4 |
| A→T | 7 |
| B→T | 8 |
 
## Solución a mano (caminos de aumento, Ford-Fulkerson)
 
| Paso | Camino | Se envía | Flujo acumulado |
|---|---|---|---|
| 1 | S→A→T | 7 | 7 |
| 2 | S→B→T | 5 | 12 |
| 3 | S→A→B→T | 3 | 15 |
 
**Flujo máximo: 15.**
 
## Justificación
Las aristas que salen de S suman 10 + 5 = 15 y ambas quedaron llenas. No puede salir más de S, así que 15 es el máximo (corte mínimo).
 
## Capacidad no es distancia
La **distancia** es lo que cuesta recorrer una arista y se busca minimizar la suma. La **capacidad** es cuánto puede pasar por ella y se busca maximizar la cantidad enviada. Por eso no se usan los pesos del grafo P–V en este ejemplo.