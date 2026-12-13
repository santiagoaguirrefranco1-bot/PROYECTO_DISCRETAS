# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import json
import os
import random

from src.grafo import validar_grafo, contar_aristas, crear_grafo_original


# Descripción de la función: agrega una arista no dirigida (en los dos sentidos)
# Parámetros: grafo, nodo y nodo_vecino (nombres de los nodos), peso (entero positivo)
# Resultado: modifica el grafo, no devuelve nada
def agregar_arista(grafo, nodo, nodo_vecino, peso):
    grafo[nodo].append((nodo_vecino, peso))
    grafo[nodo_vecino].append((nodo, peso))

# Descripción de la función: genera un grafo aleatorio conexo con pesos positivos
# Parámetros: n (número de vértices), densidad (entre 0 y 1), semilla
# Resultado: diccionario de listas de adyacencia; la misma semilla da el mismo grafo
# Ejemplo: generar_grafo(50) -> grafo con nodos "N0" a "N49" y 122 aristas
def generar_grafo(n, densidad=0.1, semilla=42):
    azar = random.Random(semilla)
    nodos = []
    grafo = {}
    for i in range(n):
        nombre = "N" + str(i)
        nodos.append(nombre)
        grafo[nombre] = []
    usadas = set()
    for i in range(1, n):
        j = azar.randrange(i)
        agregar_arista(grafo, nodos[j], nodos[i], azar.randint(100, 1000))
        usadas.add((j, i))
    total = int(densidad * n * (n - 1) / 2)
    while len(usadas) < total:
        i, j = sorted(azar.sample(range(n), 2))
        if (i, j) not in usadas:
            agregar_arista(grafo, nodos[i], nodos[j], azar.randint(100, 1000))
            usadas.add((i, j))

    return grafo


# Descripción de la función: comprueba que desde un nodo se pueda llegar a todos
# Parámetros: grafo
# Resultado: True si es conexo, False si no
def es_conexo(grafo):
    alcanzados = {next(iter(grafo))}
    cambio = True
    while cambio:
        cambio = False
        for nodo in list(alcanzados):
            for vecino, peso in grafo[nodo]:
                if vecino not in alcanzados:
                    alcanzados.add(vecino)
                    cambio = True
    return len(alcanzados) == len(grafo)


# Descripción de la función: calcula la densidad d = 2E / (V(V-1))
# Parámetros: grafo
# Resultado: float entre 0 y 1
def calcular_densidad(grafo):
    v = len(grafo)
    return 2 * contar_aristas(grafo) / (v * (v - 1))

# Descripción de la función: guarda un grafo y su densidad en un archivo JSON
# Parámetros: grafo, ruta (nombre del archivo)
# Resultado: crea el archivo
def guardar_grafo(grafo, ruta):
    datos = {
        "vertices": len(grafo),
        "aristas": contar_aristas(grafo),
        "densidad": calcular_densidad(grafo),
        "grafo": grafo,
    }
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo)


# Descripción de la función: lee un grafo guardado en JSON
# Parámetros: ruta (nombre del archivo)
# Resultado: diccionario de listas de adyacencia con tuplas
def cargar_grafo(ruta):
    with open(ruta, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    grafo = {}
    for nodo, vecinos in datos["grafo"].items():
        grafo[nodo] = []
        for vecino, peso in vecinos:
            grafo[nodo].append((vecino, peso))
    return grafo


if __name__ == "__main__":
    os.makedirs("data/grafos_experimentales", exist_ok=True)
    guardar_grafo(crear_grafo_original(), "data/grafo_original.json")

    for n in [50, 100, 500]:
        g = generar_grafo(n)
        validar_grafo(g)
        ruta = f"data/grafos_experimentales/grafo_{n:03d}.json"
        guardar_grafo(g, ruta)
        assert cargar_grafo(ruta) == g
        print(ruta, "|", contar_aristas(g), "aristas | densidad",
            round(calcular_densidad(g), 4), "| conexo:", es_conexo(g))