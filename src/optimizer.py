"""
optimizer.py — Optimización básica: plegado de constantes.

Si los dos operandos de una operación son literales, el resultado se
calcula al compilar y el nodo se sustituye por un solo literal:

    var area: entero = 4 * 5 + 2;      =>      area = 22

Se aplica sobre el AST ya anotado, antes de generar código.
"""

import ast_nodes as ast
from ast_nodes import BOOLEANO, DECIMAL, ENTERO, TEXTO


class Optimizador:
    def __init__(self):
        self.plegadas = 0      # cuántas operaciones se resolvieron al compilar

    def optimizar(self, programa: ast.Programa) -> int:
        programa.declaraciones = [self._sentencia(d) for d in programa.declaraciones]
        return self.plegadas

    # ------------------------------------------------------------------
    # Sentencias: solo se reemplazan sus expresiones
    # ------------------------------------------------------------------
    def _bloque(self, bloque: ast.Bloque) -> None:
        bloque.sentencias = [self._sentencia(s) for s in bloque.sentencias]

    def _sentencia(self, nodo):
        if isinstance(nodo, ast.DeclFuncion):
            self._bloque(nodo.cuerpo)
        elif isinstance(nodo, ast.DeclVariable):
            if nodo.inicial is not None:
                nodo.inicial = self._expr(nodo.inicial)
        elif isinstance(nodo, ast.Asignacion):
            nodo.valor = self._expr(nodo.valor)
        elif isinstance(nodo, ast.Si):
            nodo.condicion = self._expr(nodo.condicion)
            self._bloque(nodo.entonces)
            if isinstance(nodo.sino, ast.Si):
                self._sentencia(nodo.sino)
            elif nodo.sino is not None:
                self._bloque(nodo.sino)
        elif isinstance(nodo, ast.Mientras):
            nodo.condicion = self._expr(nodo.condicion)
            self._bloque(nodo.cuerpo)
        elif isinstance(nodo, ast.Para):
            nodo.inicio = self._expr(nodo.inicio)
            nodo.fin = self._expr(nodo.fin)
            self._bloque(nodo.cuerpo)
        elif isinstance(nodo, ast.Retornar):
            if nodo.valor is not None:
                nodo.valor = self._expr(nodo.valor)
        elif isinstance(nodo, ast.Escribir):
            nodo.argumentos = [self._expr(a) for a in nodo.argumentos]
        elif isinstance(nodo, ast.SentenciaLlamada):
            nodo.llamada.argumentos = [self._expr(a) for a in nodo.llamada.argumentos]
        return nodo

    # ------------------------------------------------------------------
    # Expresiones
    # ------------------------------------------------------------------
    def _literal(self, valor, tipo: str, origen: ast.Expresion) -> ast.Literal:
        self.plegadas += 1
        return ast.Literal(valor, tipo=tipo, linea=origen.linea, columna=origen.columna)

    def _expr(self, nodo: ast.Expresion) -> ast.Expresion:
        if isinstance(nodo, ast.Binaria):
            nodo.izquierda = self._expr(nodo.izquierda)
            nodo.derecha = self._expr(nodo.derecha)
            if isinstance(nodo.izquierda, ast.Literal) and isinstance(nodo.derecha, ast.Literal):
                return self._plegar_binaria(nodo)
            return nodo
        if isinstance(nodo, ast.Unaria):
            nodo.operando = self._expr(nodo.operando)
            if isinstance(nodo.operando, ast.Literal):
                valor = nodo.operando.valor
                if nodo.operador == "-":
                    return self._literal(-valor, nodo.tipo, nodo)
                return self._literal(not valor, BOOLEANO, nodo)
            return nodo
        if isinstance(nodo, ast.Promocion):
            nodo.expresion = self._expr(nodo.expresion)
            if isinstance(nodo.expresion, ast.Literal):
                # 5 usado como decimal se escribe directamente como 5.0
                return ast.Literal(float(nodo.expresion.valor), tipo=DECIMAL,
                                   linea=nodo.linea, columna=nodo.columna)
            return nodo
        if isinstance(nodo, ast.Llamada):
            nodo.argumentos = [self._expr(a) for a in nodo.argumentos]
        return nodo

    def _plegar_binaria(self, nodo: ast.Binaria) -> ast.Expresion:
        a, b, op = nodo.izquierda.valor, nodo.derecha.valor, nodo.operador
        tipo = nodo.tipo

        if op == "+":
            return self._literal(a + b, tipo, nodo)
        if op == "-":
            return self._literal(a - b, tipo, nodo)
        if op == "*":
            return self._literal(a * b, tipo, nodo)
        if op == "/":
            if b == 0:
                return nodo        # se deja para que falle en ejecución
            return self._literal(a // b if tipo == ENTERO else a / b, tipo, nodo)
        if op == "%":
            if b == 0:
                return nodo
            return self._literal(a % b, tipo, nodo)
        if op == "==":
            return self._literal(a == b, BOOLEANO, nodo)
        if op == "!=":
            return self._literal(a != b, BOOLEANO, nodo)
        if op == "<":
            return self._literal(a < b, BOOLEANO, nodo)
        if op == ">":
            return self._literal(a > b, BOOLEANO, nodo)
        if op == "<=":
            return self._literal(a <= b, BOOLEANO, nodo)
        if op == ">=":
            return self._literal(a >= b, BOOLEANO, nodo)
        if op == "y":
            return self._literal(a and b, BOOLEANO, nodo)
        if op == "o":
            return self._literal(a or b, BOOLEANO, nodo)
        return nodo


# Se exporta para documentar qué tipos pueden plegarse.
TIPOS_PLEGABLES = (ENTERO, DECIMAL, TEXTO, BOOLEANO)
