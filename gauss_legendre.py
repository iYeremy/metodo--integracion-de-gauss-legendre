"""Cuadratura de Gauss-Legendre calculada sin tablas ni bibliotecas externas."""

from math import cos, isfinite, pi


class GaussLegendre:
    """Regla de Gauss-Legendre de orden ``n`` sobre el intervalo [-1, 1].

    Los nodos se obtienen con Newton-Raphson sobre el polinomio de Legendre y
    los pesos con la fórmula derivada de la función de peso. ``N_MAXIMO`` es un
    límite práctico de esta implementación, no una restricción del método.
    """

    N_MAXIMO = 50

    def __init__(self, n, tolerancia=1e-12, max_iteraciones=100):
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n debe ser un entero positivo")
        if not 1 <= n <= self.N_MAXIMO:
            raise ValueError(f"n debe estar entre 1 y {self.N_MAXIMO}")
        if (isinstance(tolerancia, bool)
                or not isinstance(tolerancia, (int, float))
                or not isfinite(tolerancia)
                or tolerancia <= 0):
            raise ValueError("tolerancia debe ser un número real positivo y finito")
        if (isinstance(max_iteraciones, bool)
                or not isinstance(max_iteraciones, int)
                or max_iteraciones < 1):
            raise ValueError("max_iteraciones debe ser un entero positivo")

        self.n = n
        self.tolerancia = float(tolerancia)
        self.max_iteraciones = max_iteraciones
        self.nodos = self.calcular_raices()
        self.pesos = self.calcular_pesos()

    def _polinomio(self, grado, x):
        """Devuelve P_grado(x) mediante la recurrencia de Legendre."""
        if grado == 0:
            return 1.0
        anterior, actual = 1.0, float(x)
        for k in range(2, grado + 1):
            anterior, actual = actual, ((2 * k - 1) * x * actual
                                        - (k - 1) * anterior) / k
        return actual

    def polinomio_legendre(self, x):
        """Devuelve P_n(x), donde n es el orden de la regla."""
        return self._polinomio(self.n, x)

    def derivada_legendre(self, x):
        """Devuelve P'_n(x) para x dentro de (-1, 1)."""
        if not -1 < x < 1:
            raise ValueError("la derivada solo se evalúa en el intervalo abierto (-1, 1)")
        return (self.n * (x * self.polinomio_legendre(x)
                          - self._polinomio(self.n - 1, x)) / (x ** 2 - 1))

    def calcular_raices(self):
        """Calcula las raíces de P_n con Newton-Raphson y las ordena."""
        positivas = []
        for i in range(self.n // 2):
            actual = cos(pi * (i + 0.75) / (self.n + 0.5))
            for _ in range(self.max_iteraciones):
                siguiente = actual - (self.polinomio_legendre(actual)
                                      / self.derivada_legendre(actual))
                if (abs(siguiente - actual) <= self.tolerancia
                        and abs(self.polinomio_legendre(siguiente)) <= self.tolerancia):
                    positivas.append(siguiente)
                    break
                actual = siguiente
            else:
                raise ValueError(
                    f"Newton-Raphson no convergió para la raíz {i + 1} de {self.n}; "
                    f"se agotaron {self.max_iteraciones} iteraciones"
                )

        raices = [-nodo for nodo in positivas]
        if self.n % 2:
            raices.append(0.0)
        raices.extend(reversed(positivas))
        return raices

    def calcular_pesos(self):
        """Calcula los pesos en el mismo orden que los nodos."""
        pesos = []
        for nodo in self.nodos:
            peso = 2 / ((1 - nodo ** 2) * self.derivada_legendre(nodo) ** 2)
            if not isfinite(peso) or peso <= 0:
                raise ValueError(f"peso inválido en el nodo {nodo}: {peso}")
            pesos.append(peso)
        return pesos

    def integrar(self, funcion, a, b):
        """Aproxima la integral de ``funcion`` entre ``a`` y ``b``.

        Devuelve un diccionario con el resultado, los límites, el orden y una
        fila por nodo con el nodo estándar, el peso, el punto transformado, el
        valor de la función y el producto ponderado.
        """
        if not callable(funcion):
            raise TypeError("funcion debe ser una función invocable")
        for nombre, limite in (("a", a), ("b", b)):
            if (isinstance(limite, bool)
                    or not isinstance(limite, (int, float))
                    or not isfinite(limite)):
                raise ValueError(f"el límite {nombre} debe ser un número real finito")

        a, b = float(a), float(b)
        resultado = {"resultado": 0.0, "a": a, "b": b, "n": self.n, "filas": []}
        if a == b:
            return resultado

        mitad = (b - a) / 2
        centro = (a + b) / 2
        suma = 0.0
        for indice, (nodo, peso) in enumerate(zip(self.nodos, self.pesos), start=1):
            punto = centro + mitad * nodo
            try:
                valor = funcion(punto)
            except Exception as error:
                raise ValueError(
                    f"la función falló en x={punto:.12g}: {error}"
                ) from error
            if (isinstance(valor, bool)
                    or not isinstance(valor, (int, float))
                    or not isfinite(valor)):
                raise ValueError(
                    f"la función devolvió un valor no real o no finito en x={punto:.12g}: {valor}"
                )
            valor = float(valor)
            producto = peso * valor
            suma += producto
            resultado["filas"].append({
                "indice": indice,
                "nodo": nodo,
                "peso": peso,
                "punto": punto,
                "valor": valor,
                "producto": producto,
            })

        resultado["resultado"] = mitad * suma
        return resultado
