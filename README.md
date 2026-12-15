# Dijkstra + agente de IA local

Proyecto de **Matemáticas Discretas II** (Laboratorio 5, grupo 51), Universidad del Valle sede Tuluá.
Docente: Luis Germán Toro Pareja.

El proyecto implementa el algoritmo de **Dijkstra desde cero** en Python (versión lineal y versión con `heapq`), lo mide con grafos de distintos tamaños y lo conecta a un **agente de IA local** (Ollama) que explica los resultados en lenguaje natural.

**Idea central:** Python calcula la ruta de menor costo; el modelo solo redacta la explicación, y una guardia de validación comprueba que lo que dice coincida con el cálculo.

## Integrantes

| Integrante | Código |
|---|---|
| Santiago Aguirre Franco | 2569276 |
| Juan José Palma | 2569091 |
| Sara Sofía Arcila | 2569267 |

## Estructura del repositorio

```
├── README.md
├── requirements.txt
├── data/
│   ├── grafo_original.json            # grafo del enunciado
│   └── grafos_experimentales/         # grafos de 50, 100 y 500 vértices
├── src/
│   ├── grafo.py                       # grafo original, validar_grafo, actualizar_peso
│   ├── dijkstra.py                    # dijkstra (lineal) y dijkstra_heapq
│   ├── generador.py                   # genera los grafos experimentales
│   ├── benchmark.py                   # mide tiempos de las dos versiones
│   ├── graficas.py                    # gráficas de los tiempos
│   └── agente/
│       ├── cliente_ollama.py          # conexión con el modelo local
│       ├── interprete.py              # extrae origen y destino de la consulta
│       ├── agente.py                  # flujo del agente, guardia y análisis de código
│       ├── main_agente.py             # menú de consola
│       ├── consistencia.py            # prueba de consistencia (10 consultas)
│       └── evaluacion.py              # tiempo y memoria: algoritmo contra agente
├── tests/
│   └── test_dijkstra.py               # pruebas unitarias
├── resultados/                        # CSV y gráficas generados
└── docs/
    ├── conceptos/                     # Kruskal/Prim, flujo máximo, Fleury
    └── evidencias_agente/             # logs y capturas de consultas del agente
```

## Requisitos

- **Python 3** y `pip`.
- Las dependencias de Python están en `requirements.txt`:

```bash
pip install -r requirements.txt
```

- Para el **agente** además hace falta [Ollama](https://ollama.com) instalado y un modelo descargado (ver abajo). Dijkstra, las pruebas, el benchmark y las gráficas **no** necesitan Ollama.

Todos los comandos se ejecutan **desde la raíz del repositorio** (la carpeta que contiene `src/`).

## 1. Pruebas unitarias

```bash
python -m unittest discover -s tests -t .
```

Deben pasar las 10 pruebas.

## 2. Datos, benchmark y gráficas

Los grafos y los resultados ya están incluidos en el repositorio. Para regenerarlos:

```bash
python -m src.generador      # regenera data/grafo_original.json y data/grafos_experimentales/
python -m src.benchmark      # escribe resultados/mediciones.csv y resultados/resumen.csv
python -m src.graficas       # escribe resultados/graficas/tiempos.png y tiempos_log.png
```

El benchmark puede tardar un poco con el grafo de 500 vértices. Las mediciones dependen del equipo en que se ejecuten.

## 3. Agente de IA local

### 3.1 Preparar el modelo

Con Ollama instalado y encendido, descargar un modelo pequeño (el equipo usó `qwen2.5:0.5b`):

```bash
ollama pull qwen2.5:0.5b
ollama list
```

El nombre que aparece en la columna `NAME` de `ollama list` debe ser **exactamente** el mismo de la variable `MODELO` en `src/agente/cliente_ollama.py`. Si usas otro modelo, cambia esa línea. El servicio debe responder en `http://localhost:11434`.

### 3.2 Ejecutar el agente

```bash
python -m src.agente.main_agente
```

Menú:

1. **Consultar ruta de menor costo** (ejemplo: `ruta de menor costo entre P y V`). El agente muestra el resultado de Python, la explicación del modelo, la validación (correcta o incorrecta) y los tiempos.
2. **Cambiar el peso de una arista** (ejemplo: `D`, `F`, `500`). La siguiente consulta usa el grafo actualizado.
3. **Analizar el código de un archivo `.py`**: ejecuta las pruebas, y el modelo comenta el código función por función.
4. **Salir**.

Consejo para las consultas: escribe los nodos en mayúscula (`de A a E`), porque `a` y `e` en minúscula también son palabras del español y no se toman como nodos.

### 3.3 Pruebas del agente

```bash
python -m src.agente.consistencia    # 10 consultas; escribe resultados/consistencia_agente.csv
python -m src.agente.evaluacion      # mide tiempo de Dijkstra contra tiempo total del agente
```

Cada una hace varias llamadas al modelo y puede tardar uno o dos minutos. Si en Windows rediriges la salida a un archivo, usa `python -X utf8 -m ...` para conservar los acentos y el símbolo µ.

## Resultados incluidos

| Archivo | Contenido |
|---|---|
| `resultados/mediciones.csv` y `resultados/resumen.csv` | Tiempos de Dijkstra lineal y con `heapq` |
| `resultados/graficas/` | Gráficas de tiempo contra tamaño del grafo |
| `resultados/consistencia_agente.csv` | Consultas del agente, validadas contra Python |
| `docs/evidencias_agente/` | Ejemplos de consultas, análisis de código y mediciones |

## Limitaciones

- El modelo es pequeño: puede redactar mal la ruta o confundirla con el orden de selección de nodos. Por eso el cálculo lo hace Python y la guardia compara la ruta y el costo del texto con los de Dijkstra.
- Las observaciones del modelo sobre el código no son una validación; la validación definitiva son las pruebas unitarias.
- Los tiempos medidos dependen del equipo (el agente se ejecutó en CPU).
