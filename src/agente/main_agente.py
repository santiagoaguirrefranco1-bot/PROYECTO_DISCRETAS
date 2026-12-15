# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan Jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

from src.grafo import crear_grafo_original, actualizar_peso
from src.agente.agente import consultar_ruta, analizar_codigo


# Descripción de la función: muestra el menú principal del agente en consola
# Parámetros: ninguno
# Resultado: imprime las opciones disponibles
# Ejemplo: mostrar_menu() -> imprime "1. Consultar ruta ..."
def mostrar_menu():
    print("\n=== Agente Dijkstra (IA local) ===")
    print("1. Consultar ruta de menor costo")
    print("2. Cambiar el peso de una arista")
    print("3. Analizar el código de un archivo .py")
    print("4. Salir")


# Descripción de la función: atiende la opción 1 (consulta en lenguaje natural)
# Parámetros: grafo (dict de listas de adyacencia)
# Resultado: imprime resultado de Python, explicación del modelo, validación y tiempos
# Ejemplo: opcion_consultar(grafo) -> imprime "Python: ['P', 'B', ...] 1310"
def opcion_consultar(grafo):
    consulta = input("Escribe tu consulta (ej: ruta de menor costo entre P y V): ")
    try:
        r = consultar_ruta(consulta, grafo)
    except ValueError as e:
        print("No pude atender la consulta:", e)
        return
    print("Python:", r["resultado"]["ruta"], r["resultado"]["costo"])
    print("Modelo:", r["explicacion"])
    print("Validación:", "CORRECTA" if r["validacion"]["correcta"] else "INCORRECTA",
          "-", r["validacion"]["motivo"])
    print("Tiempo Dijkstra (ns):", r["tiempo_dijkstra_ns"])
    print("Tiempo total (ms):", r["tiempo_total_ns"] / 1e6)


# Descripción de la función: atiende la opción 2 (cambiar peso de una arista)
# Parámetros: grafo (dict de listas de adyacencia, se modifica en el lugar)
# Resultado: actualiza ambos sentidos de la arista o informa el error
# Ejemplo: opcion_cambiar_peso(grafo) con D, F, 500 -> D-F pasa a 500
def opcion_cambiar_peso(grafo):
    u = input("Nodo 1: ").strip().upper()
    v = input("Nodo 2: ").strip().upper()
    try:
        nuevo = int(input("Nuevo peso: "))
        actualizar_peso(grafo, u, v, nuevo)
        print(f"Arista {u}-{v} actualizada a {nuevo}.")
    except ValueError as e:
        print("No se pudo actualizar:", e)


# Descripción de la función: atiende la opción 3 (análisis de código con el modelo)
# Parámetros: ninguno
# Resultado: imprime la salida de las pruebas y las observaciones por función
# Ejemplo: opcion_analizar() con src/dijkstra.py -> imprime observaciones
def opcion_analizar():
    ruta = input("Ruta del archivo (Enter = src/dijkstra.py): ").strip() or "src/dijkstra.py"
    try:
        r = analizar_codigo(ruta)
    except (OSError, SyntaxError) as e:
        print("No pude leer el archivo:", e)
        return
    print(r["salida_pruebas"])
    for nombre, texto in r["observaciones"].items():
        print(f"\n== {nombre} ==\n{texto}")


# Descripción de la función: ciclo principal de la interfaz de consola
# Parámetros: ninguno
# Resultado: se ejecuta hasta que el usuario elige salir
# Ejemplo: main() -> muestra el menú y espera una opción
def main():
    grafo = crear_grafo_original()
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            opcion_consultar(grafo)
        elif opcion == "2":
            opcion_cambiar_peso(grafo)
        elif opcion == "3":
            opcion_analizar()
        elif opcion == "4":
            print("Hasta luego.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()