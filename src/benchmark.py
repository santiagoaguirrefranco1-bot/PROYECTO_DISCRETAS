# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import csv
import os
import platform
import statistics
import time

from src.dijkstra import dijkstra, dijkstra_heapq
from src.generador import cargar_grafo, calcular_densidad
from src.grafo import contar_aristas

REPETICIONES = 30


# Descripción de la función: mide varias veces el tiempo de un algoritmo
# Parámetros: algoritmo (función), grafo, origen, destino
# Resultado: lista de tiempos en nanosegundos
def medir(algoritmo, grafo, origen, destino):
    algoritmo(grafo, origen, destino) 
    tiempos = []
    for i in range(REPETICIONES):
        inicio = time.perf_counter_ns()
        algoritmo(grafo, origen, destino)
        fin = time.perf_counter_ns()
        tiempos.append(fin - inicio)
    return tiempos


# Descripción de la función: escribe una tabla en un archivo CSV
# Parámetros: ruta, encabezado (lista), filas (lista de listas)
# Resultado: crea el archivo
def guardar_csv(ruta, encabezado, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(encabezado)
        escritor.writerows(filas)


# Descripción de la función: mide las dos versiones en todos los grafos y guarda los CSV
# Parámetros: no recibe
# Resultado: crea resultados/mediciones.csv y resultados/resumen.csv
def main():
    casos = [
        ("data/grafo_original.json", "P", "V"),
        ("data/grafos_experimentales/grafo_050.json", "N0", "N49"),
        ("data/grafos_experimentales/grafo_100.json", "N0", "N99"),
        ("data/grafos_experimentales/grafo_500.json", "N0", "N499"),
    ]
    versiones = [("lineal", dijkstra), ("heapq", dijkstra_heapq)]
    mediciones = []
    resumen = []

    for ruta, origen, destino in casos:
        grafo = cargar_grafo(ruta)
        datos = [len(grafo), contar_aristas(grafo), round(calcular_densidad(grafo), 4)]
        for nombre, algoritmo in versiones:
            tiempos = medir(algoritmo, grafo, origen, destino)
            for i, t in enumerate(tiempos, start=1):
                mediciones.append([nombre] + datos + [i, t])
            mediana = statistics.median(tiempos)
            promedio = round(statistics.mean(tiempos))
            resumen.append([nombre] + datos + [mediana, promedio, min(tiempos), max(tiempos)])
            print(nombre, len(grafo), "vértices | mediana:", mediana, "ns | promedio:", promedio, "ns")

    os.makedirs("resultados", exist_ok=True)
    columnas = ["version", "n_vertices", "n_aristas", "densidad"]
    guardar_csv("resultados/mediciones.csv", columnas + ["repeticion", "tiempo_ns"], mediciones)
    guardar_csv("resultados/resumen.csv",
                columnas + ["mediana_ns", "promedio_ns", "minimo_ns", "maximo_ns"], resumen)

    print("Sistema:", platform.platform())
    print("Procesador:", platform.processor())
    print("Python:", platform.python_version())


if __name__ == "__main__":
    main()