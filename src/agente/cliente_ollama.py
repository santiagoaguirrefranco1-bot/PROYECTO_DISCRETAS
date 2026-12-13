# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan Jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import requests

URL_OLLAMA = "http://localhost:11434/api/chat"
MODELO = "qwen2.5:0.5b"  
TIMEOUT_SEGUNDOS = 300


# Descripción de la función: envía un prompt al modelo local de Ollama y devuelve su respuesta
# Parámetros: sistema (str, instrucciones del modelo), usuario (str, consulta con los datos)
# Resultado: str con el texto del modelo, o un mensaje de error claro si el servicio falla
# Ejemplo: consultar_modelo("Responde corto.", "Hola") -> "¡Hola! ..."
def consultar_modelo(sistema, usuario):
    cuerpo = {
        "model": MODELO,
        "stream": False,
        "think": False,   # descomentar si el modelo imprime su razonamiento
        "options": {"temperature": 0, "num_predict": 300},
        "messages": [
            {"role": "system", "content": sistema},
            {"role": "user", "content": usuario},
        ],
    }
    try:
        respuesta = requests.post(URL_OLLAMA, json=cuerpo, timeout=TIMEOUT_SEGUNDOS)
        respuesta.raise_for_status()
        return respuesta.json()["message"]["content"]
    except requests.exceptions.ConnectionError:
        return "ERROR: Ollama no está encendido (http://localhost:11434)."
    except requests.exceptions.Timeout:
        return "ERROR: el modelo tardó demasiado en responder."
    except (requests.exceptions.RequestException, KeyError) as e:
        return f"ERROR: respuesta inválida de Ollama ({e})."


if __name__ == "__main__":
    print(consultar_modelo("Responde en una frase.", "¿Qué es el algoritmo de Dijkstra?"))