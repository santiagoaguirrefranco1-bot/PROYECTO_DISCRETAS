# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan Jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import json
import time
import re
import subprocess
import sys
import ast

from src.dijkstra import dijkstra
from src.grafo import crear_grafo_original
from src.agente.interprete import extraer_origen_destino
from src.agente.cliente_ollama import consultar_modelo

PROMPT_SISTEMA = (
    "Eres un asistente que explica resultados del algoritmo de Dijkstra. "
    "Reglas obligatorias: "
    "1) Usa EXCLUSIVAMENTE los datos que te entrega el usuario en el JSON y en el resumen. "
    "2) No calcules, no corrijas y no inventes rutas, costos ni nodos. "
    "3) Si te piden algo que no está en los datos, responde: 'No tengo ese dato'. "
    "4) Responde en español, en máximo 5 líneas. Primero escribe 'Ruta:' copiando exactamente "
    "la RUTA DE MENOR COSTO y el COSTO TOTAL. Después escribe 'Orden de selección:' copiando "
    "exactamente el ORDEN DE SELECCIÓN. Son dos cosas distintas: nunca uses una en lugar de la otra."
)

# Descripción de la función: calcula el costo de una ruta sumando los pesos de sus aristas
# Parámetros: grafo (dict de listas de adyacencia), ruta (lista de nodos)
# Resultado: int con el costo total, o None si alguna arista no existe en el grafo
# Ejemplo: costo_de_ruta(grafo, ["P", "B", "D", "F", "V"]) -> 1310
def costo_de_ruta(grafo, ruta):
    total = 0
    for i in range(len(ruta) - 1):
        peso = None
        for vecino, w in grafo.get(ruta[i], []):
            if vecino == ruta[i + 1]:
                peso = w
        if peso is None:
            return None
        total += peso
    return total


# Descripción de la función: comprueba que la ruta y el costo del texto del modelo coincidan con Python
# Parámetros: texto (str del modelo), resultado (dict de Dijkstra), grafo (dict de adyacencia)
# Resultado: dict con "correcta" (bool) y "motivo" (str)
# Ejemplo: validar_respuesta("P → B → D → F → V, costo 1310", r, g) -> {"correcta": True, ...}
def validar_respuesta(texto, resultado, grafo):
    rutas = re.findall(r"\b[A-Z](?:\s*(?:→|->|—|–|-|>)\s*[A-Z]\b)+", texto)
    rutas = [re.findall(r"[A-Z]", r) for r in rutas]

    if not resultado["alcanzable"]:
        dice_no_hay = re.search(r"no existe|no hay|inalcanzable|no es posible", texto, re.IGNORECASE)
        if len(rutas) == 0 and dice_no_hay:
            return {"correcta": True, "motivo": "Informa correctamente que no hay ruta"}
        return {"correcta": False, "motivo": "Python dice que no hay ruta y el modelo no lo informa bien"}

    texto_limpio = re.sub(r"(?<=\d)[.,](?=\d{3})", "", texto)
    numeros = [int(n) for n in re.findall(r"\d+", texto_limpio)]
    costo_ok = resultado["costo"] in numeros

    ruta_ok = False
    for ruta in rutas:
        if costo_de_ruta(grafo, ruta) == resultado["costo"] and ruta[0] == resultado["ruta"][0] \
                and ruta[-1] == resultado["ruta"][-1]:
            ruta_ok = True

    if ruta_ok and costo_ok:
        return {"correcta": True, "motivo": "Ruta y costo coinciden con Python"}
    return {"correcta": False,
            "motivo": f"ruta_ok={ruta_ok}, costo_ok={costo_ok} (Python: {resultado['ruta']}, {resultado['costo']})"}

# Descripción de la función: atiende una consulta en lenguaje natural sobre la ruta de menor costo
# Parámetros: consulta , grafo 
# Resultado: dict con origen, destino, resultado , explicacion (str del modelo),
#            tiempo_dijkstra_ns y tiempo_total_ns
# Ejemplo: consultar_ruta("ruta entre P y V", grafo)["resultado"]["costo"] -> 1310
def consultar_ruta(consulta, grafo):
    inicio_total = time.perf_counter_ns()

    origen, destino = extraer_origen_destino(consulta, grafo)

    inicio = time.perf_counter_ns()
    resultado = dijkstra(grafo, origen, destino)
    tiempo_dijkstra = time.perf_counter_ns() - inicio

    if resultado["alcanzable"]:
        resumen = (f"RUTA DE MENOR COSTO (el camino): {' → '.join(resultado['ruta'])}. "
            f"COSTO TOTAL: {resultado['costo']}. "
            f"ORDEN DE SELECCIÓN (no es el camino): {', '.join(resultado['orden_extraccion'])}.")
    else:
        resumen = f"No existe ruta entre {origen} y {destino}."

    mensaje_usuario = (
        f"Consulta del usuario: {consulta}\n"
        f"Resumen calculado por Python: {resumen}\n"
        f"Datos completos (JSON): {json.dumps(resultado, ensure_ascii=False)}\n"
        "Explica el resultado siguiendo las reglas."
    )
    explicacion = consultar_modelo(PROMPT_SISTEMA, mensaje_usuario)
    validacion = validar_respuesta(explicacion, resultado, grafo)

    return {
        "origen": origen,
        "destino": destino,
        "resultado": resultado,
        "validacion": validacion,
        "explicacion": explicacion,
        "tiempo_dijkstra_ns": tiempo_dijkstra,
        "tiempo_total_ns": time.perf_counter_ns() - inicio_total,
    }

PROMPT_ANALISIS = (
    "Eres un revisor de código Python. Recibes un archivo y la salida de sus pruebas unitarias. "
    "Reglas: 1) Basa tus observaciones SOLO en el código y en la salida de las pruebas. "
    "2) No inventes errores: si no ves uno, dilo. "
    "3) Comenta estructura, lógica, condiciones de funcionamiento y posibles errores. "
    "4) Responde en español, en máximo 5 líneas."
)


# Descripción de la función: ejecuta las pruebas unitarias del proyecto con unittest
# Parámetros: ninguno (se ejecuta desde la raíz del repositorio)
# Resultado: str con la salida de las pruebas (unittest escribe en stderr)
# Ejemplo: ejecutar_pruebas() -> "Ran 10 tests ... OK"
def ejecutar_pruebas():
    try:
        proceso = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", "."],
            capture_output=True, text=True, timeout=60)
        return proceso.stderr + proceso.stdout
    except subprocess.TimeoutExpired:
        return "Las pruebas tardaron más de 60 s y se cancelaron."


# Descripción de la función: analiza un archivo .py con el modelo, función por función,
#   contrastando con la salida de las pruebas unitarias
# Parámetros: ruta_archivo (str, por ejemplo "src/dijkstra.py")
# Resultado: dict con salida_pruebas (str) y observaciones (dict nombre_función -> texto del modelo)
# Ejemplo: analizar_codigo("src/dijkstra.py")["observaciones"]["dijkstra"] -> "La función ..."
def analizar_codigo(ruta_archivo):
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        codigo = archivo.read()
    salida_pruebas = ejecutar_pruebas() 
    resumen_pruebas = "\n".join(salida_pruebas.strip().splitlines()[-3:])
    
    
    observaciones = {}
    for nodo in ast.parse(codigo).body:
        if isinstance(nodo, ast.FunctionDef):
            fuente = ast.get_source_segment(codigo, nodo)
            print(f"Analizando {nodo.name}()...", flush=True)
            mensaje_usuario = (
                f"Archivo: {ruta_archivo}, función: {nodo.name}\n"
                f"--- CÓDIGO ---\n{fuente}\n"
                f"--- SALIDA DE LAS PRUEBAS DEL PROYECTO ---\n{resumen_pruebas}\n"
                "Da tus observaciones siguiendo las reglas."
            )
            observaciones[nodo.name] = consultar_modelo(PROMPT_ANALISIS, mensaje_usuario)
    return {"salida_pruebas": salida_pruebas, "observaciones": observaciones}







if __name__ == "__main__":
    g = crear_grafo_original()
    r = consultar_ruta("¿Cuál es la ruta de menor costo entre P y V?", g)
    print("Python:", r["resultado"]["ruta"], r["resultado"]["costo"])
    print("Modelo:", r["explicacion"])
    print("Tiempo Dijkstra (ns):", r["tiempo_dijkstra_ns"])
    print("Tiempo total (ms):", r["tiempo_total_ns"] / 1e6)
    print("Validación:", "CORRECTA" if r["validacion"]["correcta"] else "INCORRECTA", "-", r["validacion"]["motivo"])