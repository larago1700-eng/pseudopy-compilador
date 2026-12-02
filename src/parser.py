"""
parser.py — Fase 2: análisis sintáctico.

Invoca al analizador sintáctico que ANTLR generó (generated/PseudoPyParser.py)
y sustituye sus mensajes en inglés por mensajes en español con línea y columna.

Recuperación de errores: se conserva la estrategia de ANTLR.
  1. Corrección a nivel de frase: si falta un solo símbolo (por ejemplo ';')
     o sobra uno, se reporta y el análisis continúa como si estuviera bien.
  2. Modo pánico: si eso no basta, se descartan tokens hasta encontrar uno
     con el que la regla actual pueda continuar (sincronización).
Gracias a eso un mismo archivo puede reportar varios errores sintácticos.
"""

from antlr4 import Token as TokenAntlr
from antlr4.error.ErrorListener import ErrorListener
from antlr4.error.ErrorStrategy import DefaultErrorStrategy

from errors import SINTACTICO, ReporteErrores
from tokens import NOMBRES_LEGIBLES, es_reservada
from utils import preparar_rutas

preparar_rutas()
from PseudoPyParser import PseudoPyParser  # noqa: E402  (generado por ANTLR)

P = PseudoPyParser

# Grupos de tokens que se resumen en una sola frase dentro de los mensajes.
_INICIO_SENTENCIA = {P.VAR, P.SI, P.MIENTRAS, P.PARA, P.RETORNAR, P.ESCRIBIR, P.IDENT}
_INICIO_EXPRESION = {P.IDENT, P.ENTERO_LIT, P.DECIMAL_LIT, P.CADENA, P.VERDADERO, P.FALSO,
                     P.PAR_IZQ, P.NO, P.MENOS}
_OPERADORES = {P.MAS, P.MENOS, P.POR, P.ENTRE, P.MODULO, P.MAYOR, P.MENOR, P.MAYOR_IGUAL,
               P.MENOR_IGUAL, P.IGUAL, P.DISTINTO, P.Y, P.O}
_TIPOS = {P.ENTERO, P.DECIMAL, P.TEXTO, P.BOOLEANO}


def _nombre_token(tipo: int) -> str:
    """Nombre de un tipo de token para mostrarlo en un mensaje."""
    if tipo == TokenAntlr.EOF:
        return NOMBRES_LEGIBLES["EOF"]
    simbolico = P.symbolicNames[tipo]
    if simbolico in NOMBRES_LEGIBLES:
        return NOMBRES_LEGIBLES[simbolico]
    literal = P.literalNames[tipo] if tipo < len(P.literalNames) else "<INVALID>"
    return literal if literal != "<INVALID>" else simbolico


def _describir_esperados(conjunto) -> str:
    """Convierte el conjunto de tokens esperados en una frase corta."""
    tipos = set()
    for intervalo in conjunto.intervals:
        tipos.update(intervalo)
    tipos.discard(TokenAntlr.EPSILON)

    partes = []
    if _INICIO_SENTENCIA <= tipos:
        partes.append("una sentencia")
        tipos -= _INICIO_SENTENCIA
        if P.FUNCION in tipos:
            partes.append("una declaración de función")
            tipos.discard(P.FUNCION)
    if _INICIO_EXPRESION <= tipos:
        partes.append("una expresión")
        tipos -= _INICIO_EXPRESION
    if _TIPOS <= tipos:
        partes.append("un tipo de dato (entero, decimal, texto o booleano)")
        tipos -= _TIPOS
    if len(tipos & _OPERADORES) >= 4:
        partes.append("un operador")
        tipos -= _OPERADORES

    # El resto se nombra uno por uno; el fin de archivo siempre al final.
    resto = sorted(tipos, key=lambda t: (t == TokenAntlr.EOF, t))
    partes.extend(_nombre_token(t) for t in resto)

    if not partes:
        return "otro símbolo"
    if len(partes) == 1:
        return partes[0]
    return ", ".join(partes[:-1]) + " o " + partes[-1]


def _mostrar(token) -> str:
    """Texto de un token para citarlo en un mensaje."""
    if token is None or token.type == TokenAntlr.EOF:
        return "el fin del archivo"
    return f"'{token.text}'"


def _es_reservada(token) -> bool:
    if token is None or token.type == TokenAntlr.EOF:
        return False
    return es_reservada(P.symbolicNames[token.type])


class EstrategiaErrores(DefaultErrorStrategy):
    """Estrategia de ANTLR con los mensajes traducidos y más precisos."""

    def __init__(self, reporte: ReporteErrores):
        super().__init__()
        self.reporte = reporte

    def _reportar(self, recognizer, linea: int, columna: int, mensaje: str) -> None:
        self.reporte.reportar(SINTACTICO, linea, columna, mensaje)
        recognizer._syntaxErrors += 1

    # --- Falta un símbolo (se inserta uno "virtual" y se continúa) ---------
    def reportMissingToken(self, recognizer):
        if self.inErrorRecoveryMode(recognizer):
            return
        self.beginErrorCondition(recognizer)
        actual = recognizer.getCurrentToken()
        conjunto = self.getExpectedTokens(recognizer)
        esperado = _describir_esperados(conjunto)

        # El error se ubica justo después del último token correcto.
        anterior = recognizer.getTokenStream().LT(-1)
        if anterior is not None:
            linea, columna = anterior.line, anterior.column + len(anterior.text) + 1
        else:
            linea, columna = actual.line, actual.column + 1

        if P.PAR_DER in conjunto:
            mensaje = f"Paréntesis sin cerrar: falta ')' antes de {_mostrar(actual)}"
        elif P.LLAVE_DER in conjunto and len(conjunto) == 1:
            mensaje = f"Bloque sin cerrar: falta '}}' antes de {_mostrar(actual)}"
        else:
            mensaje = f"Falta {esperado} antes de {_mostrar(actual)}"
        self._reportar(recognizer, linea, columna, mensaje)

    # --- Sobra un símbolo (se descarta y se continúa) -----------------------
    def reportUnwantedToken(self, recognizer):
        if self.inErrorRecoveryMode(recognizer):
            return
        self.beginErrorCondition(recognizer)
        actual = recognizer.getCurrentToken()
        esperado = _describir_esperados(self.getExpectedTokens(recognizer))

        if actual.type == P.PAR_DER:
            mensaje = f"Paréntesis de cierre ')' sin su paréntesis de apertura; se esperaba {esperado}"
        elif _es_reservada(actual):
            mensaje = f"Palabra reservada {_mostrar(actual)} mal ubicada; se esperaba {esperado}"
        else:
            mensaje = f"Símbolo inesperado {_mostrar(actual)}; se esperaba {esperado}"
        self._reportar(recognizer, actual.line, actual.column + 1, mensaje)

    # --- El símbolo encontrado no corresponde a la regla --------------------
    def reportInputMismatch(self, recognizer, e):
        token = e.offendingToken
        esperado = _describir_esperados(e.getExpectedTokens())

        if token.type == TokenAntlr.EOF:
            mensaje = f"Fin de archivo inesperado; se esperaba {esperado}"
        elif _es_reservada(token):
            mensaje = f"Palabra reservada {_mostrar(token)} mal ubicada; se esperaba {esperado}"
        else:
            mensaje = f"Se encontró {_mostrar(token)} pero se esperaba {esperado}"
        self._reportar(recognizer, token.line, token.column + 1, mensaje)

    # --- Ninguna alternativa de la regla coincide ---------------------------
    def reportNoViableAlternative(self, recognizer, e):
        token = e.offendingToken
        if _es_reservada(token):
            mensaje = f"Palabra reservada {_mostrar(token)} mal ubicada"
        else:
            mensaje = f"Estructura inválida cerca de {_mostrar(token)}"
        self._reportar(recognizer, token.line, token.column + 1, mensaje)


class _EscuchaRespaldo(ErrorListener):
    """Atrapa cualquier otro error de ANTLR que no pase por la estrategia."""

    def __init__(self, reporte: ReporteErrores):
        super().__init__()
        self.reporte = reporte

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.reporte.reportar(SINTACTICO, line, column + 1, f"Error de sintaxis ({msg})")


def analizar_sintaxis(flujo, reporte: ReporteErrores):
    """
    Valida la estructura gramatical del programa.

    Recibe el flujo de tokens de la fase léxica y devuelve el árbol de
    derivación de ANTLR (regla inicial: programa).
    """
    analizador = PseudoPyParser(flujo)
    analizador.removeErrorListeners()
    analizador.addErrorListener(_EscuchaRespaldo(reporte))
    analizador._errHandler = EstrategiaErrores(reporte)
    return analizador.programa()
