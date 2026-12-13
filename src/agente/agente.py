import json
import time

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
    "4) Responde en español, en máximo 5 líneas, indicando la ruta, el costo total "
    "y el orden en que se seleccionaron los nodos."
)


# Descripción de la función: atiende una consulta en lenguaje natural sobre la ruta de menor costo
# Parámetros: consulta (str), grafo (dict de listas de adyacencia)
# Resultado: dict con origen, destino, resultado (dict de Dijkstra), explicacion (str del modelo),
#            tiempo_dijkstra_ns y tiempo_total_ns
# Ejemplo: consultar_ruta("ruta entre P y V", grafo)["resultado"]["costo"] -> 1310
def consultar_ruta(consulta, grafo):
    inicio_total = time.perf_counter_ns()

    origen, destino = extraer_origen_destino(consulta, grafo)

    inicio = time.perf_counter_ns()
    resultado = dijkstra(grafo, origen, destino)
    tiempo_dijkstra = time.perf_counter_ns() - inicio

    if resultado["alcanzable"]:
        resumen = f"Ruta: {' → '.join(resultado['ruta'])}. Costo total: {resultado['costo']}."
    else:
        resumen = f"No existe ruta entre {origen} y {destino}."

    mensaje_usuario = (
        f"Consulta del usuario: {consulta}\n"
        f"Resumen calculado por Python: {resumen}\n"
        f"Datos completos (JSON): {json.dumps(resultado, ensure_ascii=False)}\n"
        "Explica el resultado siguiendo las reglas."
    )
    explicacion = consultar_modelo(PROMPT_SISTEMA, mensaje_usuario)

    return {
        "origen": origen,
        "destino": destino,
        "resultado": resultado,
        "explicacion": explicacion,
        "tiempo_dijkstra_ns": tiempo_dijkstra,
        "tiempo_total_ns": time.perf_counter_ns() - inicio_total,
    }


if __name__ == "__main__":
    g = crear_grafo_original()
    r = consultar_ruta("¿Cuál es la ruta de menor costo entre P y V?", g)
    print("Python:", r["resultado"]["ruta"], r["resultado"]["costo"])
    print("Modelo:", r["explicacion"])
    print("Tiempo Dijkstra (ns):", r["tiempo_dijkstra_ns"])
    print("Tiempo total (ms):", r["tiempo_total_ns"] / 1e6)