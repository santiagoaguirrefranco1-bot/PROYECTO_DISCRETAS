# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

# Infinito: sirve como "distancia desconocida" al inicio del algoritmo
import heapq

INFINITO = float("inf")


#Descripción de la función: calcula la ruta de costo mínimo entre dos nodos usando Dijkstra
#Parámetros: grafo, origen, destino
#Resultado: diccionario con alcanzable, ruta, costo, distancias, predecesores, orden_extraccion,
#nodos_extraidos y relajaciones_realizadas
#Ejemplo: dijkstra(grafo, "P", "V") -> ruta ["P","B","D","F","V"], costo 1310

def dijkstra(grafo, origen, destino):

    if origen not in grafo or destino not in grafo:
        raise ValueError("El origen o el destino no existen en el grafo")
    for nodo in grafo:
        for vecino, peso in grafo[nodo]:
            if peso < 0:
                raise ValueError(f"Peso negativo en la arista {nodo}-{vecino}: {peso}")
            
    distancia = {}      
    predecesor = {}     
    fijado = {}         
    for nodo in grafo:
        distancia[nodo] = INFINITO
        predecesor[nodo] = None
        fijado[nodo] = False
    distancia[origen] = 0

    orden_extraccion = []       
    relajaciones_realizadas = 0   

    while True:
        actual = None
        menor = INFINITO
        for nodo in grafo:
            if not fijado[nodo] and distancia[nodo] < menor:
                menor = distancia[nodo]
                actual = nodo

        if actual is None:
            break

        fijado[actual] = True
        orden_extraccion.append(actual)

        if actual == destino:
            break

        for vecino, peso in grafo[actual]:
            if not fijado[vecino]:
                nueva_distancia = distancia[actual] + peso
                if nueva_distancia < distancia[vecino]:
                    distancia[vecino] = nueva_distancia
                    predecesor[vecino] = actual
                    relajaciones_realizadas += 1

    alcanzable = distancia[destino] != INFINITO
    ruta = []
    costo = None
    if alcanzable:
        costo = distancia[destino]
        nodo = destino
        while nodo is not None:
            ruta.append(nodo)
            nodo = predecesor[nodo]
        ruta.reverse()      

    distancias_salida = {}
    for nodo in grafo:
        if distancia[nodo] == INFINITO:
            distancias_salida[nodo] = None
        else:
            distancias_salida[nodo] = distancia[nodo]

    return {
        "alcanzable": alcanzable,
        "ruta": ruta,
        "costo": costo,
        "distancias": distancias_salida,
        "predecesores": predecesor,
        "orden_extraccion": orden_extraccion,
        "nodos_extraidos": len(orden_extraccion),
        "relajaciones_realizadas": relajaciones_realizadas,
    }


# Descripción de la función: calcula la ruta de costo mínimo con Dijkstra usando una cola de
#   prioridad (heapq)
# Parámetros: grafo, origen, destino
#Resultado: diccionario con alcanzable, ruta, costo, distancias, predecesores, orden_extraccion,
#nodos_extraidos y relajaciones_realizadas
# Ejemplo: dijkstra_heapq(grafo, "P", "V") -> ruta ["P","B","D","F","V"], costo 1310
def dijkstra_heapq(grafo, origen, destino):
    if origen not in grafo or destino not in grafo:
        raise ValueError("El origen o el destino no existen en el grafo")
    for nodo in grafo:
        for vecino, peso in grafo[nodo]:
            if peso < 0:
                raise ValueError(f"Peso negativo en la arista {nodo}-{vecino}: {peso}")
    distancia = {}
    predecesor = {}
    fijado = {}
    for nodo in grafo:
        distancia[nodo] = INFINITO
        predecesor[nodo] = None
        fijado[nodo] = False
    distancia[origen] = 0

    orden_extraccion = []
    relajaciones_realizadas = 0
    cola = [(0, origen)]

    while len(cola) > 0:
        
        distancia_cola, actual = heapq.heappop(cola)

        if fijado[actual]:
            continue

        fijado[actual] = True
        orden_extraccion.append(actual)

        if actual == destino:
            break

        for vecino, peso in grafo[actual]:
            if not fijado[vecino]:
                nueva_distancia = distancia[actual] + peso
                if nueva_distancia < distancia[vecino]:
                    distancia[vecino] = nueva_distancia
                    predecesor[vecino] = actual
                    relajaciones_realizadas += 1
                    heapq.heappush(cola, (nueva_distancia, vecino))

    alcanzable = distancia[destino] != INFINITO
    ruta = []
    costo = None
    if alcanzable:
        costo = distancia[destino]
        nodo = destino
        while nodo is not None:
            ruta.append(nodo)
            nodo = predecesor[nodo]
        ruta.reverse()

    distancias_salida = {}
    for nodo in grafo:
        if distancia[nodo] == INFINITO:
            distancias_salida[nodo] = None
        else:
            distancias_salida[nodo] = distancia[nodo]

    return {
        "alcanzable": alcanzable,
        "ruta": ruta,
        "costo": costo,
        "distancias": distancias_salida,
        "predecesores": predecesor,
        "orden_extraccion": orden_extraccion,
        "nodos_extraidos": len(orden_extraccion),
        "relajaciones_realizadas": relajaciones_realizadas,
    }

if __name__ == "__main__":
    from src.grafo import crear_grafo_original

    g = crear_grafo_original()
    r = dijkstra(g, "P", "V")
    print("Ruta:", r["ruta"])
    print("Costo:", r["costo"])
    print("Orden de extracción:", r["orden_extraccion"])
    print("Distancias:", r["distancias"])
    print("Predecesores:", r["predecesores"])
    print("Extraídos / relajaciones:", r["nodos_extraidos"], "/", r["relajaciones_realizadas"])
