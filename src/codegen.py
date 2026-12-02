"""
codegen.py — Fase 4: generación de código.

Traduce el AST anotado a un programa Python equivalente (traducción
dirigida por la sintaxis: cada tipo de nodo tiene su regla de traducción).

La traducción usa los tipos que calculó el análisis semántico. Ejemplos:
  entero / entero        ->  a // b      (división entera)
  decimal / decimal      ->  a / b
  escribir(un_booleano)  ->  print("verdadero" if x else "falso")
  entero usado como decimal -> float(x)

Además guarda, para cada línea de Python generada, la línea del archivo
fuente de la que salió. Así un error en ejecución puede reportarse con la
línea del programa PseudoPy y no con la del código generado.
"""

import json

import ast_nodes as ast
from ast_nodes import BOOLEANO, DECIMAL, ENTERO, TEXTO, VACIO

SANGRIA = "    "

# PseudoPy -> Python
_OPERADORES = {"y": "and", "o": "or", "==": "==", "!=": "!=", "<": "<", ">": ">",
               "<=": "<=", ">=": ">=", "+": "+", "-": "-", "*": "*", "/": "/", "%": "%"}

# Precedencia de los operadores en Python (mayor número = se evalúa antes).
_PRECEDENCIA = {"or": 1, "and": 2, "not": 3,
                "==": 4, "!=": 4, "<": 4, ">": 4, "<=": 4, ">=": 4,
                "+": 5, "-": 5, "*": 6, "/": 6, "//": 6, "%": 6}
_PREC_UNARIO = 7
_PREC_ATOMO = 9
_PREC_CONDICIONAL = 0      # expresión  a if c else b

_ANOTACIONES = {ENTERO: "int", DECIMAL: "float", TEXTO: "str", BOOLEANO: "bool", VACIO: "None"}
_VALOR_INICIAL = {ENTERO: "0", DECIMAL: "0.0", TEXTO: '""', BOOLEANO: "False"}


class GeneradorPython:
    def __init__(self):
        self.lineas: list[str] = []
        self.mapa_lineas: dict[int, int] = {}   # línea de Python -> línea de PseudoPy
        self.nivel = 0                          # nivel de sangría actual

    # ------------------------------------------------------------------
    # Entrada
    # ------------------------------------------------------------------
    def generar(self, programa: ast.Programa, nombre_fuente: str = "") -> str:
        self._emitir(f"# Código Python generado por PseudoPy a partir de: {nombre_fuente}")
        self._emitir("# Este archivo se genera automáticamente; los cambios deben hacerse en el fuente.")
        anterior_fue_funcion = True     # evita una línea en blanco de más al inicio
        self._emitir("")
        for declaracion in programa.declaraciones:
            es_funcion = isinstance(declaracion, ast.DeclFuncion)
            if es_funcion and not anterior_fue_funcion:
                self._emitir("")
            self._sentencia(declaracion)
            if es_funcion:
                self._emitir("")
            anterior_fue_funcion = es_funcion
        while self.lineas and self.lineas[-1] == "":
            self.lineas.pop()
        return "\n".join(self.lineas) + "\n"

    def _emitir(self, texto: str, linea_fuente: int = 0) -> None:
        self.lineas.append((SANGRIA * self.nivel + texto) if texto else "")
        if linea_fuente:
            self.mapa_lineas[len(self.lineas)] = linea_fuente

    # ------------------------------------------------------------------
    # Sentencias
    # ------------------------------------------------------------------
    def _sentencia(self, nodo) -> None:
        getattr(self, "_s_" + type(nodo).__name__)(nodo)

    def _cuerpo(self, sentencias: list, linea_fuente: int) -> None:
        self.nivel += 1
        if not sentencias:
            self._emitir("pass", linea_fuente)      # Python no admite bloques vacíos
        for sentencia in sentencias:
            self._sentencia(sentencia)
        self.nivel -= 1

    def _s_DeclFuncion(self, nodo: ast.DeclFuncion) -> None:
        parametros = ", ".join(f"{p.simbolo.nombre_py}: {_ANOTACIONES[p.tipo]}"
                               for p in nodo.parametros)
        retorno = _ANOTACIONES[nodo.tipo_retorno]
        self._emitir(f"def {nodo.simbolo.nombre_py}({parametros}) -> {retorno}:", nodo.linea)
        self.nivel += 1
        if nodo.globales_asignadas:
            self._emitir("global " + ", ".join(sorted(nodo.globales_asignadas)), nodo.linea)
        if not nodo.cuerpo.sentencias:
            self._emitir("pass", nodo.linea)
        for sentencia in nodo.cuerpo.sentencias:
            self._sentencia(sentencia)
        self.nivel -= 1

    def _s_DeclVariable(self, nodo: ast.DeclVariable) -> None:
        if nodo.inicial is not None:
            valor = self._expr(nodo.inicial)
        else:
            valor = _VALOR_INICIAL[nodo.tipo]       # valor por omisión según el tipo
        self._emitir(f"{nodo.simbolo.nombre_py} = {valor}", nodo.linea)

    def _s_Asignacion(self, nodo: ast.Asignacion) -> None:
        self._emitir(f"{nodo.simbolo.nombre_py} = {self._expr(nodo.valor)}", nodo.linea)

    def _s_Si(self, nodo: ast.Si, palabra: str = "if") -> None:
        self._emitir(f"{palabra} {self._expr(nodo.condicion)}:", nodo.linea)
        self._cuerpo(nodo.entonces.sentencias, nodo.linea)
        if isinstance(nodo.sino, ast.Si):
            self._s_Si(nodo.sino, "elif")           # sino si  ->  elif
        elif nodo.sino is not None:
            self._emitir("else:", nodo.sino.linea)
            self._cuerpo(nodo.sino.sentencias, nodo.sino.linea)

    def _s_Mientras(self, nodo: ast.Mientras) -> None:
        self._emitir(f"while {self._expr(nodo.condicion)}:", nodo.linea)
        self._cuerpo(nodo.cuerpo.sentencias, nodo.linea)

    def _s_Para(self, nodo: ast.Para) -> None:
        inicio = self._expr(nodo.inicio)
        # 'hasta' incluye el valor final; range() de Python lo excluye.
        if isinstance(nodo.fin, ast.Literal):
            fin = str(nodo.fin.valor + 1)
        else:
            fin = self._expr(nodo.fin, _PRECEDENCIA["+"]) + " + 1"
        self._emitir(f"for {nodo.simbolo.nombre_py} in range({inicio}, {fin}):", nodo.linea)
        self._cuerpo(nodo.cuerpo.sentencias, nodo.linea)

    def _s_Retornar(self, nodo: ast.Retornar) -> None:
        if nodo.valor is None:
            self._emitir("return", nodo.linea)
        else:
            self._emitir(f"return {self._expr(nodo.valor)}", nodo.linea)

    def _s_Escribir(self, nodo: ast.Escribir) -> None:
        argumentos = ", ".join(self._para_mostrar(a) for a in nodo.argumentos)
        self._emitir(f"print({argumentos})", nodo.linea)

    def _s_SentenciaLlamada(self, nodo: ast.SentenciaLlamada) -> None:
        self._emitir(self._expr(nodo.llamada), nodo.linea)

    # ------------------------------------------------------------------
    # Expresiones
    # ------------------------------------------------------------------
    def _para_mostrar(self, expr: ast.Expresion) -> str:
        """Los booleanos se muestran como verdadero/falso, no como True/False."""
        if expr.tipo == BOOLEANO:
            if isinstance(expr, ast.Literal):
                return '"verdadero"' if expr.valor else '"falso"'
            return f'"verdadero" if {self._expr(expr, 1)} else "falso"'
        return self._expr(expr)

    def _expr(self, nodo: ast.Expresion, minima: int = 0) -> str:
        """
        Traduce una expresión. Si su precedencia es menor que 'minima',
        la encierra entre paréntesis para conservar el orden de evaluación.
        """
        texto, precedencia = getattr(self, "_e_" + type(nodo).__name__)(nodo)
        if precedencia < minima:
            return f"({texto})"
        return texto

    def _e_Literal(self, nodo: ast.Literal):
        valor = nodo.valor
        if isinstance(valor, bool):
            return ("True" if valor else "False"), _PREC_ATOMO
        if isinstance(valor, str):
            return json.dumps(valor, ensure_ascii=False), _PREC_ATOMO
        if valor < 0:
            return repr(valor), _PREC_UNARIO
        return repr(valor), _PREC_ATOMO

    def _e_Identificador(self, nodo: ast.Identificador):
        return nodo.simbolo.nombre_py, _PREC_ATOMO

    def _e_Promocion(self, nodo: ast.Promocion):
        return f"float({self._expr(nodo.expresion)})", _PREC_ATOMO

    def _e_Unaria(self, nodo: ast.Unaria):
        if nodo.operador == "no":
            return "not " + self._expr(nodo.operando, _PRECEDENCIA["not"]), _PRECEDENCIA["not"]
        return "-" + self._expr(nodo.operando, _PREC_UNARIO + 1), _PREC_UNARIO

    def _e_Binaria(self, nodo: ast.Binaria):
        operador = _OPERADORES[nodo.operador]
        # La división entre dos enteros es división entera.
        if nodo.operador == "/" and nodo.tipo == ENTERO:
            operador = "//"
        precedencia = _PRECEDENCIA[operador]
        if precedencia == 4:
            # Python encadena comparaciones (a < b < c); se evita con paréntesis.
            izquierda = self._expr(nodo.izquierda, precedencia + 1)
        else:
            izquierda = self._expr(nodo.izquierda, precedencia)
        derecha = self._expr(nodo.derecha, precedencia + 1)
        return f"{izquierda} {operador} {derecha}", precedencia

    def _e_Llamada(self, nodo: ast.Llamada):
        if nodo.predefinida:
            return self._predefinida(nodo)
        argumentos = ", ".join(self._expr(a) for a in nodo.argumentos)
        return f"{nodo.simbolo.nombre_py}({argumentos})", _PREC_ATOMO

    def _predefinida(self, nodo: ast.Llamada):
        argumento = nodo.argumentos[0]
        if nodo.nombre == "aTexto":
            if argumento.tipo == TEXTO:
                return self._e_cualquiera(argumento)
            if argumento.tipo == BOOLEANO:
                return (f'"verdadero" if {self._expr(argumento, 1)} else "falso"',
                        _PREC_CONDICIONAL)
            return f"str({self._expr(argumento)})", _PREC_ATOMO
        if nodo.nombre == "aEntero":
            return f"int({self._expr(argumento)})", _PREC_ATOMO
        if nodo.nombre == "aDecimal":
            return f"float({self._expr(argumento)})", _PREC_ATOMO
        return f"len({self._expr(argumento)})", _PREC_ATOMO     # longitud

    def _e_cualquiera(self, nodo: ast.Expresion):
        return getattr(self, "_e_" + type(nodo).__name__)(nodo)


def generar_python(programa: ast.Programa, nombre_fuente: str = ""):
    """Devuelve (código Python, mapa línea Python -> línea fuente)."""
    generador = GeneradorPython()
    codigo = generador.generar(programa, nombre_fuente)
    return codigo, generador.mapa_lineas
