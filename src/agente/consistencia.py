# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan Jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import csv
import os

from src.grafo import crear_grafo_original, actualizar_peso
from src.dijkstra import dijkstra
from src.agente.agente import consultar_ruta

# (consulta, cambio de peso opcional como (u, v, peso) o None)
CONSULTAS = [
    ("ruta de menor costo entre P y V", None),
    ("ruta de menor costo entre V y P", None),
    ("ruta de menor costo de A a E", None),
    ("ruta de menor costo de B a F", None),
    ("ruta de menor costo de C a V", None),
    ("ruta de menor costo de D a P", None),
    ("ruta de menor costo de E a A", None),
    ("ruta de menor costo de F a P", None),
    ("ruta de menor costo entre P y V", ("D", "F", 500)),
    ("ruta de menor costo de P a V", ("B", "E", 100)),
]


# Descripción de la función: ejecuta las consultas de prueba, valida cada respuesta y guarda el CSV
# Parámetros: ruta_csv (str, destino del archivo)
# Resultado: crea el CSV y devuelve la precisión en porcentaje (float)
# Ejemplo: ejecutar_consistencia("resultados/consistencia_agente.csv") -> 90.0
def ejecutar_consistencia(ruta_csv="resultados/consistencia_agente.csv"):
    filas = []
    correctas = 0
    for i, (consulta, cambio) in enumerate(CONSULTAS, start=1):
        grafo = crear_grafo_original()          # grafo limpio para cada consulta
        nota = ""
        if cambio:
            actualizar_peso(grafo, cambio[0], cambio[1], cambio[2])
            nota = f" con {cambio[0]}–{cambio[1]} = {cambio[2]}"
        r = consultar_ruta(consulta, grafo)
        ok = r["validacion"]["correcta"]
        correctas += 1 if ok else 0
        filas.append([i, r["origen"], r["destino"] + nota, " → ".join(r["resultado"]["ruta"]),
                    r["resultado"]["costo"], r["explicacion"].replace("\n", " "),
                    "correcto" if ok else "incorrecto"])
        print(f"{i}/{len(CONSULTAS)} {'correcto' if ok else 'incorrecto'}", flush=True)

    os.makedirs(os.path.dirname(ruta_csv), exist_ok=True)
    with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["n", "origen", "destino", "ruta_python", "costo_python",
                            "respuesta_agente", "validacion"])
        escritor.writerows(filas)
    return correctas / len(CONSULTAS) * 100


if __name__ == "__main__":
    print("Precisión (%):", ejecutar_consistencia())