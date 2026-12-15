# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import os
from datetime import datetime

from src.grafo import crear_grafo_original, actualizar_peso
from src.agente.agente import consultar_ruta, analizar_codigo
from src.agente.cliente_ollama import consultar_modelo, MODELO

CARPETA = "docs/evidencias_agente"


# Descripción de la función: guarda un texto de evidencia en la carpeta de evidencias del agente
# Parámetros: nombre (str, nombre del archivo), texto (str, contenido a guardar)
# Resultado: crea el archivo con el modelo y la fecha en la primera línea
# Ejemplo: guardar("prueba.txt", "hola") -> docs/evidencias_agente/prueba.txt
def guardar(nombre, texto):
    os.makedirs(CARPETA, exist_ok=True)
    with open(os.path.join(CARPETA, nombre), "w", encoding="utf-8") as archivo:
        archivo.write(f"Modelo: {MODELO} | Fecha: {datetime.now():%Y-%m-%d %H:%M}\n\n{texto}\n")


# Descripción de la función: ejecuta una consulta del agente y devuelve el resultado como texto legible
# Parámetros: consulta (str), grafo (dict de listas de adyacencia)
# Resultado: str con consulta, resultado de Python, respuesta del modelo, validación y tiempos
# Ejemplo: texto_consulta("ruta entre P y V", grafo) -> "Consulta: ... Python: [...] 1310 ..."
def texto_consulta(consulta, grafo):
    r = consultar_ruta(consulta, grafo)
    ok = "CORRECTA" if r["validacion"]["correcta"] else "INCORRECTA"
    return (f"Consulta: {consulta}\n"
            f"Python: {r['resultado']['ruta']} costo={r['resultado']['costo']}\n"
            f"Orden de selección (Python): {r['resultado']['orden_extraccion']}\n"
            f"Modelo: {r['explicacion']}\n"
            f"Validación: {ok} - {r['validacion']['motivo']}\n"
            f"Tiempo Dijkstra (ns): {r['tiempo_dijkstra_ns']}\n"
            f"Tiempo total (ms): {r['tiempo_total_ns'] / 1e6:.1f}")


# Descripción de la función: genera los 4 archivos de evidencia del agente
# Parámetros: ninguno (se ejecuta desde la raíz del repositorio)
# Resultado: crea consulta_normal.txt, consulta_peso_modificado.txt, analisis_dijkstra.txt
#            y salida_modelo_sin_datos.txt en docs/evidencias_agente/
# Ejemplo: generar() -> "Evidencias guardadas en docs/evidencias_agente/"
def generar():
    consulta = "ruta de menor costo entre P y V"

    print("1/4 consulta normal...", flush=True)
    guardar("consulta_normal.txt", texto_consulta(consulta, crear_grafo_original()))

    print("2/4 consulta con peso modificado (D-F = 500)...", flush=True)
    grafo = crear_grafo_original()
    antes = texto_consulta(consulta, grafo)
    actualizar_peso(grafo, "D", "F", 500)
    despues = texto_consulta(consulta, grafo)
    guardar("consulta_peso_modificado.txt",
            f"=== ANTES (grafo original) ===\n{antes}\n\n=== DESPUÉS (D-F = 500) ===\n{despues}")

    print("3/4 análisis de código de src/dijkstra.py (puede tardar)...", flush=True)
    r = analizar_codigo("src/dijkstra.py")
    partes = [r["salida_pruebas"]]
    for nombre, texto in r["observaciones"].items():
        partes.append(f"== {nombre} ==\n{texto}")
    guardar("analisis_dijkstra.txt", "\n\n".join(partes))

    print("4/4 modelo respondiendo sin datos de apoyo...", flush=True)
    respuesta = consultar_modelo("Responde en una frase.", "¿Qué es el algoritmo de Dijkstra?")
    guardar("salida_modelo_sin_datos.txt",
            "Pregunta: ¿Qué es el algoritmo de Dijkstra? (sin datos calculados por Python)\n"
            f"Respuesta del modelo: {respuesta}")

    print("Evidencias guardadas en", CARPETA)


if __name__ == "__main__":
    generar()