# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan Jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import re


# Descripción de la función: extrae el nodo de origen y el de destino de una consulta en español
# Parámetros: consulta (str), grafo (dict de listas de adyacencia, para saber qué nodos son válidos)
# Resultado: tupla (origen, destino); ValueError si no encuentra dos nodos válidos
# Ejemplo: extraer_origen_destino("ruta de menor costo entre P y V", grafo) -> ("P", "V")
def extraer_origen_destino(consulta, grafo):
    candidatos = re.findall(r"\b[A-Za-z]\b", consulta)   # letras sueltas
    nodos = []
    for letra in candidatos:
        es_mayuscula = letra.isupper()
        es_palabra_comun = letra.lower() in ("a", "e")    # "a" y "e" también son palabras del español
        if (es_mayuscula or not es_palabra_comun) and letra.upper() in grafo:
            nodos.append(letra.upper())

    if len(nodos) < 2:
        raise ValueError("No encontré dos nodos válidos. Escríbelos en mayúscula, por ejemplo: 'de A a E'.")
    return nodos[0], nodos[1]


if __name__ == "__main__":
    from src.grafo import crear_grafo_original
    g = crear_grafo_original()
    pruebas = [
        "ruta de menor costo entre P y V",
        "de A a E",
        "cual es el camino de d a f",
        "dime algo",
    ]
    for p in pruebas:
        try:
            print(p, "->", extraer_origen_destino(p, g))
        except ValueError as e:
            print(p, "->", e)