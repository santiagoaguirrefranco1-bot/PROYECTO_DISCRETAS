# Kruskal y Prim

## Propósito
Los dos encuentran un **árbol de expansión mínima (MST)**: conectan todos los vértices, sin ciclos, con el menor costo total. Con 8 vértices el árbol tiene 7 aristas.

## Kruskal
Ordena las aristas de menor a mayor y toma cada una si no forma un ciclo.

| Arista | Peso | ¿Se toma? |
|---|---|---|
| D–F | 180 | Sí |
| B–D | 220 | Sí |
| C–D | 250 | Sí |
| E–F | 250 | Sí |
| D–E | 300 | No (forma ciclo) |
| P–A | 350 | Sí |
| E–V | 350 | Sí |
| F–V | 390 | No (forma ciclo) |
| A–C | 400 | Sí |

Ya hay 7 aristas. **Costo total: 2000.**

## Prim
Empieza en un vértice y en cada paso agrega la arista más barata que conecte un vértice nuevo. Desde P: P–A (350), A–C (400), C–D (250), D–F (180), B–D (220), E–F (250), E–V (350). **Costo total: 2000**, el mismo árbol.

## Por qué no resuelven el camino P–V
Minimizan el costo de conectar **todo** el grafo, no el costo de ir de un punto a otro.

- Camino P–V dentro del árbol: P–A–C–D–F–E–V = **1780**.
- Camino mínimo con Dijkstra: P–B–D–F–V = **1310**.

El árbol no usa P–B ni F–V, que sí hacen parte de la ruta más corta.