# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import csv
import os

import matplotlib.pyplot as plt


# Descripción de la función: lee del resumen los puntos de una versión
# Parámetros: version ("lineal" o "heapq")
# Resultado: dos listas, vértices y medianas en milisegundos
def leer_datos(version):
    vertices = []
    medianas = []
    with open("resultados/resumen.csv", "r", encoding="utf-8") as archivo:
        for fila in csv.DictReader(archivo):
            if fila["version"] == version:
                vertices.append(int(fila["n_vertices"]))
                medianas.append(float(fila["mediana_ns"]) / 1_000_000)
    return vertices, medianas


# Descripción de la función: dibuja la gráfica de tiempo contra número de vértices
# Parámetros: escala ("linear" o "log"), nombre (archivo PNG de salida)
# Resultado: guarda la imagen en resultados/graficas/
def graficar(escala, nombre):
    plt.figure()
    for version in ["lineal", "heapq"]:
        vertices, medianas = leer_datos(version)
        plt.plot(vertices, medianas, marker="o", label=version)
    plt.yscale(escala)
    plt.xlabel("Número de vértices")
    plt.ylabel("Tiempo mediano (ms)")
    plt.title("Dijkstra: lineal vs heapq (escala " + ("logarítmica" if escala == "log" else "lineal") + ")")
    plt.legend()
    plt.grid(True)
    plt.savefig("resultados/graficas/" + nombre, dpi=150)
    plt.close()


if __name__ == "__main__":
    os.makedirs("resultados/graficas", exist_ok=True)
    graficar("linear", "tiempos.png")
    graficar("log", "tiempos_log.png")
    print("Gráficas guardadas en resultados/graficas/")