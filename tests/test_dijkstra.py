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
class PruebasDijkstra(unittest.TestCase):

    def setUp(self):
        self.grafo = crear_grafo_original()

    def test_encuentra_ruta_P_a_V(self):
        r = dijkstra(self.grafo, "P", "V")
        self.assertTrue(r["alcanzable"])
        self.assertEqual(r["ruta"], ["P", "B", "D", "F", "V"])
        self.assertEqual(r["costo"], 1310)
        self.assertEqual(r["orden_extraccion"], ["P", "A", "B", "D", "C", "F", "E", "V"])
        self.assertEqual(r["nodos_extraidos"], 8)
        self.assertEqual(r["relajaciones_realizadas"], 8)

    def test_destino_inalcanzable(self):
        self.grafo["Z"] = []        
        r = dijkstra(self.grafo, "P", "Z")
        self.assertFalse(r["alcanzable"])
        self.assertEqual(r["ruta"], [])
        self.assertIsNone(r["costo"])
        self.assertIsNone(r["distancias"]["Z"])

    def test_rechaza_peso_negativo(self):
        grafo = {"X": [("Y", -5)], "Y": [("X", -5)]}
        with self.assertRaises(ValueError):
            dijkstra(grafo, "X", "Y")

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

    def test_costo_simetrico(self):
        ida = dijkstra(self.grafo, "P", "V")
        vuelta = dijkstra(self.grafo, "V", "P")
        self.assertEqual(ida["costo"], vuelta["costo"])
        self.assertEqual(vuelta["ruta"], ["V", "F", "D", "B", "P"])

    def test_origen_igual_destino(self):
        r = dijkstra(self.grafo, "P", "P")
        self.assertTrue(r["alcanzable"])
        self.assertEqual(r["ruta"], ["P"])
        self.assertEqual(r["costo"], 0)

    def test_nodo_inexistente(self):
        with self.assertRaises(ValueError):
            dijkstra(self.grafo, "P", "Q")
        with self.assertRaises(ValueError):
            dijkstra(self.grafo, "Q", "V")

    def test_cambio_de_peso(self):
        actualizar_peso(self.grafo, "D", "F", 500)
        r = dijkstra(self.grafo, "P", "V")
        self.assertEqual(r["ruta"], ["P", "B", "E", "V"])
        self.assertEqual(r["costo"], 1370)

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