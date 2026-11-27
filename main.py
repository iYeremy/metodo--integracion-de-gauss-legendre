"""Programa de consola para integrar con Gauss-Legendre."""

import ast
from math import cos, e, exp, fabs, isfinite, log, log10, pi, sin, sqrt, tan

from gauss_legendre import GaussLegendre

CONSTANTES = {"pi": pi, "e": e}
FUNCIONES = {
    "sin": sin, "cos": cos, "tan": tan, "exp": exp,
    "log": log, "log10": log10, "sqrt": sqrt, "fabs": fabs,
}
NODOS_PERMITIDOS = (
    ast.Expression, ast.BinOp, ast.UnaryOp, ast.Call, ast.Name, ast.Load,
    ast.Constant, ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow,
    ast.UAdd, ast.USub,
)


def _validar_nombre(nombre):
    """Acepta solo la variable x y las constantes declaradas."""
    if nombre != "x" and nombre not in CONSTANTES:
        raise ValueError(f"nombre no permitido: {nombre}")


def _validar_numero(valor):
    """Acepta solo números reales, sin booleanos ni complejos."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError("solo se permiten números enteros o decimales")
    return valor


def _validar_llamada(nodo):
    """Acepta solo funciones de la lista blanca con un argumento."""
    if not isinstance(nodo.func, ast.Name) or nodo.func.id not in FUNCIONES:
        raise ValueError("función no permitida; usa " + ", ".join(sorted(FUNCIONES)))
    if len(nodo.args) != 1 or nodo.keywords:
        raise ValueError(f"{nodo.func.id} recibe un solo argumento")


class _Evaluador(ast.NodeVisitor):
    """Interpreta únicamente el árbol permitido, sin usar eval."""

    def __init__(self, x):
        self.x = x

    def visit_Expression(self, nodo):
        return self.visit(nodo.body)

    def visit_Name(self, nodo):
        _validar_nombre(nodo.id)
        return self.x if nodo.id == "x" else CONSTANTES[nodo.id]

    def visit_Constant(self, nodo):
        return _validar_numero(nodo.value)

    def visit_BinOp(self, nodo):
        izquierdo, derecho = self.visit(nodo.left), self.visit(nodo.right)
        try:
            if isinstance(nodo.op, ast.Add):
                return izquierdo + derecho
            if isinstance(nodo.op, ast.Sub):
                return izquierdo - derecho
            if isinstance(nodo.op, ast.Mult):
                return izquierdo * derecho
            if isinstance(nodo.op, ast.Div):
                return izquierdo / derecho
            return izquierdo ** derecho
        except (ZeroDivisionError, OverflowError, ValueError) as error:
            raise ValueError(f"operación no válida: {error}") from error

    def visit_UnaryOp(self, nodo):
        valor = self.visit(nodo.operand)
        return valor if isinstance(nodo.op, ast.UAdd) else -valor

    def visit_Call(self, nodo):
        _validar_llamada(nodo)
        nombre = nodo.func.id
        valor = self.visit(nodo.args[0])
        try:
            return FUNCIONES[nombre](valor)
        except (ValueError, OverflowError) as error:
            raise ValueError(f"no se puede calcular {nombre}({valor:.12g}): {error}") from error

    def generic_visit(self, nodo):
        raise ValueError(f"expresión no permitida: {type(nodo).__name__}")


def construir_funcion(texto):
    """Convierte una expresión de la lista blanca en una función f(x)."""
    if not texto.strip():
        raise ValueError("la expresión está vacía")
    try:
        arbol = ast.parse(texto.strip(), mode="eval")
    except SyntaxError as error:
        raise ValueError(f"expresión mal escrita: {error.msg}") from error
    nodos = list(ast.walk(arbol))
    nombres_de_funcion = {id(nodo.func) for nodo in nodos if isinstance(nodo, ast.Call)}
    for nodo in nodos:
        if not isinstance(nodo, NODOS_PERMITIDOS):
            raise ValueError(f"expresión no permitida: {type(nodo).__name__}")
        if isinstance(nodo, ast.Name) and id(nodo) not in nombres_de_funcion:
            _validar_nombre(nodo.id)
        if isinstance(nodo, ast.Call):
            _validar_llamada(nodo)
        if isinstance(nodo, ast.Constant):
            _validar_numero(nodo.value)

    def funcion(x):
        return _Evaluador(x).visit(arbol)

    return funcion


def pedir_expresion():
    """Pide la función hasta que la expresión sea válida."""
    while True:
        texto = input("Funcion f(x): ").strip()
        try:
            return construir_funcion(texto)
        except (SyntaxError, ValueError) as error:
            print(f"Error: {error}. Intenta de nuevo.")


def pedir_limite(mensaje):
    """Pide un límite de integración finito."""
    while True:
        texto = input(mensaje).strip()
        try:
            valor = float(texto)
        except ValueError:
            print("Error: escribe un número, por ejemplo 2 o -1.5.")
            continue
        if not isfinite(valor):
            print("Error: el número debe ser finito.")
            continue
        return valor


def pedir_orden():
    """Pide un número de puntos válido y devuelve la regla creada."""
    while True:
        texto = input("Cantidad de puntos: ").strip()
        try:
            return GaussLegendre(int(texto))
        except (TypeError, ValueError) as error:
            print(f"Error: {error}. Escribe un entero entre 1 y {GaussLegendre.N_MAXIMO}.")


def mostrar(resultado):
    """Muestra la tabla de evaluación y el resultado final."""
    print()
    print(f"Orden: {resultado['n']}   Intervalo: [{resultado['a']:g}, {resultado['b']:g}]")
    print()
    titulo = (f"{'#':>3}  {'nodo t':>16}  {'peso w':>16}  {'punto x':>16}"
              f"  {'f(x)':>16}  {'w*f(x)':>16}")
    print(titulo)
    print("-" * len(titulo))
    for fila in resultado["filas"]:
        print(f"{fila['indice']:>3}  {fila['nodo']:>16.10f}  {fila['peso']:>16.10f}"
              f"  {fila['punto']:>16.10f}  {fila['valor']:>16.10f}"
              f"  {fila['producto']:>16.10f}")
    if not resultado["filas"]:
        print("(sin evaluaciones: los límites son iguales)")

    factor = (resultado["b"] - resultado["a"]) / 2
    suma = sum(fila["producto"] for fila in resultado["filas"])
    print()
    print(f"Suma de productos: {suma:.12f}")
    print(f"Factor (b-a)/2: {factor:.12f}")
    print(f"Resultado aproximado: {resultado['resultado']:.12f}")


def main():
    """Ejecuta el flujo completo de la consola."""
    print("=== INTEGRACION GAUSS-LEGENDRE ===")
    funcion = pedir_expresion()
    a = pedir_limite("Limite inferior: ")
    b = pedir_limite("Limite superior: ")
    regla = pedir_orden()
    try:
        resultado = regla.integrar(funcion, a, b)
    except (TypeError, ValueError) as error:
        print(f"Error: {error}")
        return
    mostrar(resultado)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nSaliendo.")
