#PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5


# Descripción de la función: construye el grafo original del proyecto (8 nodos, 13 aristas)
# Parámetros: no recibe argumentos
# Resultado: diccionario de listas de adyacencia grafo no dirigido.
# Ejemplo: crear_grafo_original(): ["P"] -> [("A", 350), ("B", 520)]
def crear_grafo_original():
    return {
        "P": [("A", 350), ("B", 520)],
        "A": [("P", 350), ("C", 400), ("D", 600)],
        "B": [("P", 520), ("D", 220), ("E", 500)],
        "C": [("A", 400), ("D", 250), ("F", 450)],
        "D": [("A", 600), ("B", 220), ("C", 250), ("F", 180), ("E", 300)],
        "E": [("B", 500), ("D", 300), ("F", 250), ("V", 350)],
        "F": [("C", 450), ("D", 180), ("E", 250), ("V", 390)],
        "V": [("E", 350), ("F", 390)],
    }


# Descripción de la función: valida que el grafo sea correcto (nodos existentes,
#             pesos positivos y simetría, porque el grafo es no dirigido)
# Parámetros: grafo (diccionario de listas de adyacencia)
# Resultado: True si es válido; devuelve ValueError si no lo es
# Ejemplo: validar_grafo(grafo) -> True
def validar_grafo(grafo):
    for nodos, vecinos in grafo.items():
        for nodos_vecinos, peso in vecinos:
            # valida si el vecino es nodo del grafo 
            if nodos_vecinos not in grafo:
                raise ValueError(f"El nodo {nodos_vecinos} (vecino de {nodos}) no existe en el grafo")
            if peso <= 0:
                raise ValueError(f"Peso no positivo en la arista {nodos}-{nodos_vecinos}: {peso}")
            # debe existir (nodos, peso) en la lista de nodos_vecinos
            if (nodos, peso) not in grafo[nodos_vecinos]:
                raise ValueError(f"Arista asimétrica: {nodos}-{nodos_vecinos} con peso {peso}")
    return True

# Descripción de la función: cuenta las aristas del grafo no dirigido
# Parámetros: grafo (diccionario de listas de adyacencia)
# Resultado: int con el número de aristas 
# Ejemplo: contar_aristas(grafo) -> 13
def contar_aristas(grafo):
    suma_grados = sum(len(vecinos) for vecinos in grafo.values())
    return suma_grados // 2

# Descripción de la función: cambia el peso de una arista en ambos sentidos
# Parámetros: grafo, nodos, nodos_vecinos, nuevo_peso
# Resultado: modifica el grafo en el lugar; ValueError si la arista no existe
#   o si el nuevo peso no es positivo.
# Ejemplo: actualizar_peso(grafo, "D", "F", 500) -> D-F y F-D pasan a 500
def actualizar_peso(grafo, nodos, nodos_vecinos, nuevo_peso):
    if nuevo_peso <= 0:
        raise ValueError("El nuevo peso debe ser positivo")
    if nodos not in grafo or nodos_vecinos not in grafo:
        raise ValueError("Alguno de los nodos no existe en el grafo")
    # Buscar la arista nodos-nodos_vecinos en la lista de nodos
    encontrada = False
    for i in range(len(grafo[nodos])):
        vecino = grafo[nodos][i][0]      # primer elemento de la tupla: el vecino
        if vecino == nodos_vecinos:
            grafo[nodos][i] = (nodos_vecinos, nuevo_peso)   # reemplazar la tupla completa
            encontrada = True

    # Si nunca se encontró, la arista no existe
    if not encontrada:
        raise ValueError(f"La arista {nodos}-{nodos_vecinos} no existe")

    # Hacer lo mismo en la lista de nodos_vecinos (el otro sentido)
    for i in range(len(grafo[nodos_vecinos])):
        vecino = grafo[nodos_vecinos][i][0]
        if vecino == nodos:
            grafo[nodos_vecinos][i] = (nodos, nuevo_peso)

if __name__ == "__main__":
    g = crear_grafo_original()
    print("Válido:", validar_grafo(g))
    print("Aristas:", contar_aristas(g), "| Suma de grados:", sum(len(x) for x in g.values()))