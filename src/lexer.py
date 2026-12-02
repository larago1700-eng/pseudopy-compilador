"""
lexer.py — Fase 1: análisis léxico.

Invoca al analizador léxico que ANTLR generó (generated/PseudoPyLexer.py),
convierte sus tokens a la estructura Token del proyecto y reporta los
errores léxicos: símbolos que no pertenecen al lenguaje y cadenas sin cerrar.
"""

from antlr4 import CommonTokenStream, InputStream
from antlr4 import Token as TokenAntlr

from errors import LEXICO, ReporteErrores
from tokens import Token, categoria_de
from utils import preparar_rutas

preparar_rutas()
from PseudoPyLexer import PseudoPyLexer  # noqa: E402  (generado por ANTLR)


def analizar_lexico(texto: str, reporte: ReporteErrores):
    """
    Convierte el texto fuente en tokens.

    Devuelve (flujo, tokens):
      flujo   CommonTokenStream que consume el analizador sintáctico
      tokens  lista de Token para mostrar la tabla de tokens
    """
    analizador = PseudoPyLexer(InputStream(texto))
    # Se quitan los avisos en inglés de ANTLR; los errores se reportan abajo.
    analizador.removeErrorListeners()

    flujo = CommonTokenStream(analizador)
    flujo.fill()  # lee todos los tokens hasta el fin del archivo

    tokens: list[Token] = []
    for t in flujo.tokens:
        if t.type == TokenAntlr.EOF:
            continue
        nombre = PseudoPyLexer.symbolicNames[t.type]
        linea, columna = t.line, t.column + 1

        if t.type == PseudoPyLexer.CARACTER_INVALIDO:
            reporte.reportar(LEXICO, linea, columna, f"Símbolo no reconocido '{t.text}'")
        elif t.type == PseudoPyLexer.CADENA_SIN_CERRAR:
            reporte.reportar(LEXICO, linea, columna,
                             "Cadena de texto sin cerrar: falta la comilla doble final")

        tokens.append(Token(nombre, categoria_de(nombre), t.text, linea, columna))

    return flujo, tokens
