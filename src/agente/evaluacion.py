# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan Jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import statistics
import tracemalloc

from src.grafo import crear_grafo_original
from src.dijkstra import dijkstra
from src.agente.agente import consultar_ruta

REPETICIONES = 10


# Descripción de la función: mide tiempo y memoria de Dijkstra solo y del agente completo
# Parámetros: ninguno (usa el grafo original y la consulta P a V)
# Resultado: imprime medianas de tiempo y la memoria pico de Python en Dijkstra
# Ejemplo: medir() -> "Mediana Dijkstra (µs): 27.1"
def medir():
    grafo = crear_grafo_original()
    consultar_ruta("ruta de menor costo entre P y V", grafo)   # calentamiento: carga el modelo

    t_dijkstra, t_total = [], []
    for _ in range(REPETICIONES):
        r = consultar_ruta("ruta de menor costo entre P y V", grafo)
        t_dijkstra.append(r["tiempo_dijkstra_ns"])
        t_total.append(r["tiempo_total_ns"])

    tracemalloc.start()
    dijkstra(grafo, "P", "V")
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print("Mediana Dijkstra (µs):", statistics.median(t_dijkstra) / 1e3)
    print("Mediana agente total (ms):", statistics.median(t_total) / 1e6)
    print("Promedio agente total (ms):", statistics.mean(t_total) / 1e6)
    print("Memoria pico de Python en Dijkstra (KiB):", pico / 1024)


if __name__ == "__main__":
    medir()