# PROYECTO DISCRETAS 2
# Integrante1: Santiago Aguirre Franco – 2569276
# Integrante2: Juan jose Palma – 2569091
# Integrante3: Sara Sofia Arcila – 2569267
# Docente: Luis Germán Toro Pareja
# Número de grupo: 51
# Laboratorio 5

import unittest

from src.grafo import crear_grafo_original, actualizar_peso
from src.dijkstra import dijkstra, dijkstra_heapq


# Descripción de la clase: pruebas unitarias de dijkstra() sobre el grafo original
#   original y sobre grafos pequeños armados a mano para casos especiales
# Atributos: , se crea de nuevo antes de cada prueba
class PruebasDijkstra(unittest.TestCase):

    # Descripción de la función: prepara un grafo limpio antes de cada prueba, para que lo que
    #   una prueba modifique no afecte a las demás
    # Parámetros: self (instancia de la clase de pruebas)
    # Resultado: deja self.grafo con el grafo original (8 nodos, 13 aristas)
    # Ejemplo: tras setUp(), self.grafo["P"] -> [("A", 350), ("B", 520)]

    def setUp(self):
        self.grafo = crear_grafo_original()

    # Descripción de la función: (a) verifica que Dijkstra encuentra la ruta cuando existe,
    #   comparando con los valores de referencia del plan
    # Parámetros: self (instancia de la clase de pruebas)
    # Resultado: pasa si la ruta, el costo, el orden de extracción y los contadores coinciden;
    #   falla con AssertionError si alguno es distinto
    # Ejemplo: dijkstra(grafo, "P", "V") -> ruta P,B,D,F,V con costo 1310

    def test_encuentra_ruta_P_a_V(self):
        r = dijkstra(self.grafo, "P", "V")
        self.assertTrue(r["alcanzable"])
        self.assertEqual(r["ruta"], ["P", "B", "D", "F", "V"])
        self.assertEqual(r["costo"], 1310)
        self.assertEqual(r["orden_extraccion"], ["P", "A", "B", "D", "C", "F", "E", "V"])
        self.assertEqual(r["nodos_extraidos"], 8)
        self.assertEqual(r["relajaciones_realizadas"], 8)

    # Descripción de la función: (b) verifica que se informa "sin ruta" cuando el destino es
    #   inalcanzable (se agrega un nodo aislado dentro de la prueba)
    # Parámetros: self (instancia de la clase de pruebas).
    # Resultado: pasa si alcanzable es False, la ruta es [], el costo es None y la distancia
    #   a Z es None.
    # Ejemplo: dijkstra(grafo_con_Z_aislado, "P", "Z") -> alcanzable False

    def test_destino_inalcanzable(self):
        self.grafo["Z"] = []        
        r = dijkstra(self.grafo, "P", "Z")
        self.assertFalse(r["alcanzable"])
        self.assertEqual(r["ruta"], [])
        self.assertIsNone(r["costo"])
        self.assertIsNone(r["distancias"]["Z"])

    # Descripción de la función: (c) verifica que Dijkstra rechaza pesos negativos, porque el
    #   algoritmo solo es correcto con pesos no negativos
    # Parámetros: self (instancia de la clase de pruebas)
    # Resultado: pasa si dijkstra() lanza ValueError; falla si no lanza nada o lanza otro error
    # Ejemplo: dijkstra({"X": [("Y", -5)], "Y": [("X", -5)]}, "X", "Y") -> ValueError

    def test_rechaza_peso_negativo(self):
        grafo = {"X": [("Y", -5)], "Y": [("X", -5)]}
        with self.assertRaises(ValueError):
            dijkstra(grafo, "X", "Y")

    # Descripción de la función: (d) verifica un caso con dos rutas de igual costo. Como el
    #   algoritmo puede elegir cualquiera, se verifica el costo y se acepta cualquiera de las rutas
    # Parámetros: self (instancia de la clase de pruebas)
    # Resultado: pasa si el costo es 2 y la ruta es S-A-T o S-B-T
    # Ejemplo: dijkstra(rombo, "S", "T") -> costo 2, ruta ["S","A","T"] o ["S","B","T"]

    def test_rutas_de_igual_costo(self):
        grafo = {
            "S": [("A", 1), ("B", 1)],
            "A": [("S", 1), ("T", 1)],
            "B": [("S", 1), ("T", 1)],
            "T": [("A", 1), ("B", 1)],
        }
        r = dijkstra(grafo, "S", "T")
        self.assertEqual(r["costo"], 2)
        self.assertIn(r["ruta"], (["S", "A", "T"], ["S", "B", "T"]))

    # Descripción de la función: (e) verifica varios pares origen/destino contra costos
    #   calculados aparte, no con el propio programa
    # Parámetros: self (instancia de la clase de pruebas)
    # Resultado: pasa si el costo de cada par coincide; subTest indica cuál par falló
    # Ejemplo: dijkstra(grafo, "C", "E") -> costo 550

    def test_varios_pares(self):
        casos = [
            ("P", "A", 350),
            ("P", "D", 740),
            ("A", "V", 1170),
            ("C", "E", 550),
            ("B", "F", 400),
        ]
        for origen, destino, costo_esperado in casos:
            with self.subTest(origen=origen, destino=destino):
                r = dijkstra(self.grafo, origen, destino)
                self.assertEqual(r["costo"], costo_esperado)

    # Descripción de la función: verifica que el costo de ir y volver es el mismo, porque el
    #   grafo es no dirigido, y que la ruta de vuelta es la de ida al revés
    # Parámetros: self (instancia de la clase de pruebas)
    # Resultado: pasa si el costo P->V es igual al V->P y la ruta de vuelta es V,F,D,B,P
    # Ejemplo: dijkstra(grafo, "V", "P") -> ruta ["V","F","D","B","P"], costo 1310
    def test_costo_simetrico(self):
        ida = dijkstra(self.grafo, "P", "V")
        vuelta = dijkstra(self.grafo, "V", "P")
        self.assertEqual(ida["costo"], vuelta["costo"])
        self.assertEqual(vuelta["ruta"], ["V", "F", "D", "B", "P"])

    # Descripción de la función: verifica el caso borde en que el origen y el destino son el
    #   mismo nodo.
    # Parámetros: self (instancia de la clase de pruebas)
    # Resultado: pasa si es alcanzable, la ruta tiene un solo nodo y el costo es 0
    # Ejemplo: dijkstra(grafo, "P", "P") -> ruta ["P"], costo 0
    def test_origen_igual_destino(self):
        r = dijkstra(self.grafo, "P", "P")
        self.assertTrue(r["alcanzable"])
        self.assertEqual(r["ruta"], ["P"])
        self.assertEqual(r["costo"], 0)

    # Descripción de la función: verifica que se rechaza un origen o un destino que no
    #   existen en el grafo
    # Parámetros: self (instancia de la clase de pruebas)
    # Resultado: pasa si dijkstra() lanza ValueError en los dos casos
    # Ejemplo: dijkstra(grafo, "P", "Q") -> ValueError
    def test_nodo_inexistente(self):
        with self.assertRaises(ValueError):
            dijkstra(self.grafo, "P", "Q")
        with self.assertRaises(ValueError):
            dijkstra(self.grafo, "Q", "V")

    # Descripción de la función: verifica que, al cambiar el peso de una arista con
    #   actualizar_peso, Dijkstra elige otra ruta
    # Parámetros: self (instancia de la clase de pruebas)
    # Resultado: pasa si con D-F = 500 la ruta es P,B,E,V con costo 1370
    # Ejemplo: actualizar_peso(grafo, "D", "F", 500); dijkstra(grafo, "P", "V") -> costo 1370
    def test_cambio_de_peso(self):
        actualizar_peso(self.grafo, "D", "F", 500)
        r = dijkstra(self.grafo, "P", "V")
        self.assertEqual(r["ruta"], ["P", "B", "E", "V"])
        self.assertEqual(r["costo"], 1370)

    # Descripción de la función: verifica que la versión lineal y la de heapq dan el mismo
    #   resultado en TODOS los pares de nodos del grafo original (8 x 8 = 64 pares).
    # Parámetros: self (instancia de la clase de pruebas).
    # Resultado: pasa si para cada par coinciden alcanzable y costo (no se compara la ruta,
    #   porque con empates cada versión podría elegir una ruta distinta igual de buena).
    # Ejemplo: dijkstra(g, "A", "F")["costo"] == dijkstra_heapq(g, "A", "F")["costo"]
    def test_lineal_igual_a_heapq(self):
        for origen in self.grafo:
            for destino in self.grafo:
                with self.subTest(origen=origen, destino=destino):
                    a = dijkstra(self.grafo, origen, destino)
                    b = dijkstra_heapq(self.grafo, origen, destino)
                    self.assertEqual(a["alcanzable"], b["alcanzable"])
                    self.assertEqual(a["costo"], b["costo"])

if __name__ == "__main__":
    unittest.main()