"""Pruebas de la cuadratura y del analizador de expresiones."""

import unittest
from math import erf, exp, pi, sqrt

from gauss_legendre import GaussLegendre
from main import construir_funcion

TOLERANCIA = 1e-10


class PruebasGaussLegendre(unittest.TestCase):
    def test_x_cuadrado_en_menos_uno_uno(self):
        resultado = GaussLegendre(2).integrar(lambda x: x ** 2, -1, 1)
        self.assertAlmostEqual(resultado["resultado"], 2 / 3, delta=TOLERANCIA)

    def test_x_quinta_en_menos_uno_uno(self):
        resultado = GaussLegendre(3).integrar(lambda x: x ** 5, -1, 1)
        self.assertAlmostEqual(resultado["resultado"], 0, delta=TOLERANCIA)

    def test_x_cuadrado_entre_dos_y_cinco(self):
        resultado = GaussLegendre(2).integrar(lambda x: x ** 2, 2, 5)
        self.assertAlmostEqual(resultado["resultado"], 39, delta=TOLERANCIA)

    def test_constante_uno_entre_cero_y_cuatro(self):
        resultado = GaussLegendre(1).integrar(lambda x: 1, 0, 4)
        self.assertAlmostEqual(resultado["resultado"], 4, delta=TOLERANCIA)

    def test_grado_maximo_polinomico(self):
        resultado = GaussLegendre(2).integrar(lambda x: x ** 3, 0, 2)
        self.assertAlmostEqual(resultado["resultado"], 4, delta=TOLERANCIA)

    def test_funcion_no_polinomica(self):
        referencia = sqrt(pi) / 2 * erf(1)
        resultado = GaussLegendre(8).integrar(lambda x: exp(-x ** 2), 0, 1)
        self.assertAlmostEqual(resultado["resultado"], referencia, delta=1e-12)

    def test_intervalo_invertido_cambia_el_signo(self):
        directo = GaussLegendre(2).integrar(lambda x: x ** 2, 2, 5)
        invertido = GaussLegendre(2).integrar(lambda x: x ** 2, 5, 2)
        self.assertAlmostEqual(invertido["resultado"], -directo["resultado"],
                               delta=TOLERANCIA)

    def test_limites_iguales_devuelve_cero_y_sin_filas(self):
        resultado = GaussLegendre(3).integrar(lambda x: 1 / x, 2, 2)
        self.assertEqual(resultado["resultado"], 0)
        self.assertEqual(resultado["filas"], [])

    def test_estructura_del_desglose(self):
        resultado = GaussLegendre(3).integrar(lambda x: x ** 2, 0, 1)
        self.assertEqual(len(resultado["filas"]), 3)
        for fila in resultado["filas"]:
            self.assertAlmostEqual(fila["producto"], fila["peso"] * fila["valor"],
                                   delta=TOLERANCIA)
            self.assertAlmostEqual(fila["punto"],
                                   (fila["nodo"] + 1) / 2, delta=TOLERANCIA)

    def test_nodos_y_pesos(self):
        for orden in (1, 2, 3, 5, 10, 50):
            with self.subTest(orden=orden):
                regla = GaussLegendre(orden)
                self.assertEqual(len(regla.nodos), orden)
                self.assertEqual(len(regla.pesos), orden)
                self.assertTrue(all(-1 < nodo < 1 for nodo in regla.nodos))
                self.assertEqual(regla.nodos, sorted(regla.nodos))
                self.assertTrue(all(peso > 0 for peso in regla.pesos))
                self.assertAlmostEqual(sum(regla.pesos), 2, delta=1e-12)

    def test_derivada_no_acepta_extremos(self):
        with self.assertRaises(ValueError):
            GaussLegendre(3).derivada_legendre(1)

    def test_error_de_convergencia(self):
        with self.assertRaisesRegex(ValueError, "no convergi"):
            GaussLegendre(5, max_iteraciones=1)

    def test_ordenes_invalidos(self):
        for orden in (0, -1, 2.5, True, "2", 51):
            with self.subTest(orden=orden), self.assertRaises((TypeError, ValueError)):
                GaussLegendre(orden)

    def test_limites_invalidos(self):
        regla = GaussLegendre(2)
        for limite in ("abc", float("nan"), float("inf"), True, None):
            with self.subTest(limite=limite), self.assertRaises((TypeError, ValueError)):
                regla.integrar(lambda x: x, limite, 1)

    def test_funcion_no_invocable(self):
        with self.assertRaises(TypeError):
            GaussLegendre(2).integrar("x**2", 0, 1)

    def test_valores_no_reales_de_la_funcion(self):
        regla = GaussLegendre(2)
        for funcion in (lambda x: complex(x, 1), lambda x: float("nan"),
                        lambda x: float("inf")):
            with self.subTest(funcion=funcion), self.assertRaises(ValueError):
                regla.integrar(funcion, 0, 1)

    def test_error_en_la_evaluacion(self):
        with self.assertRaisesRegex(ValueError, "falló"):
            GaussLegendre(3).integrar(lambda x: 1 / x, -1, 1)


class PruebasExpresiones(unittest.TestCase):
    def test_expresiones_permitidas(self):
        casos = {"x**2": 0.25, "sin(x)": 0.479425538604203,
                 "exp(-x**2)": 0.7788007830714049, "pi*e + 2.5": 11.039734222673566,
                 "-x": -0.5, "fabs(x)": 0.5, "log(x+2)": 0.9162907318741551,
                 "log10(x+3)": 0.5440680443502757, "tan(x)": 0.5463024898437905,
                 "cos(x)": 0.8775825618903728, "sqrt(x+1)": 1.224744871391589}
        for texto, esperado in casos.items():
            with self.subTest(texto=texto):
                self.assertAlmostEqual(construir_funcion(texto)(0.5), esperado,
                                       delta=TOLERANCIA)

    def test_expresiones_rechazadas(self):
        casos = ["__import__('os')", "x[0]", "[i for i in range(2)]", "lambda: 1",
                 "x.__class__", "(x:=1)", "foo(x)", "sin(x, 2)", "True", "1j",
                 "x; y", "(x for x in [1])", "sin(x=1)", "", "(1,2)"]
        for texto in casos:
            with self.subTest(texto=texto), self.assertRaises(ValueError):
                construir_funcion(texto)

    def test_errores_de_dominio(self):
        for texto in ("sqrt(x)", "log(x)", "1/(x+1)"):
            with self.subTest(texto=texto), self.assertRaises(ValueError):
                construir_funcion(texto)(-1)

    def test_integracion_con_expresion_de_usuario(self):
        resultado = GaussLegendre(2).integrar(construir_funcion("x**2"), 2, 5)
        self.assertAlmostEqual(resultado["resultado"], 39, delta=TOLERANCIA)


if __name__ == "__main__":
    unittest.main(verbosity=2)
