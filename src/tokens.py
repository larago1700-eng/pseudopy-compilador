"""
tokens.py — Definición de los tokens de PseudoPy.

ANTLR numera los tokens a partir de grammar/PseudoPy.g4. Este módulo les da
una categoría legible (para la tabla de tokens) y un nombre en español
(para los mensajes de error).
"""

from dataclasses import dataclass

# ----------------------------------------------------------------------
# Categorías de token
# ----------------------------------------------------------------------
PALABRA_RESERVADA = "PALABRA_RESERVADA"
TIPO_DATO = "TIPO_DATO"
LITERAL_LOGICO = "LITERAL_LOGICO"
OPERADOR_LOGICO = "OPERADOR_LOGICO"
OPERADOR = "OPERADOR"
DELIMITADOR = "DELIMITADOR"
NUMERO_ENTERO = "NUMERO_ENTERO"
NUMERO_DECIMAL = "NUMERO_DECIMAL"
CADENA = "CADENA"
IDENTIFICADOR = "IDENTIFICADOR"
ERROR = "ERROR"

# Nombre simbólico del token (el de la gramática) -> categoría
CATEGORIAS = {
    "FUNCION": PALABRA_RESERVADA, "VAR": PALABRA_RESERVADA, "SI": PALABRA_RESERVADA,
    "SINO": PALABRA_RESERVADA, "MIENTRAS": PALABRA_RESERVADA, "PARA": PALABRA_RESERVADA,
    "DESDE": PALABRA_RESERVADA, "HASTA": PALABRA_RESERVADA, "RETORNAR": PALABRA_RESERVADA,
    "ESCRIBIR": PALABRA_RESERVADA,
    "ENTERO": TIPO_DATO, "DECIMAL": TIPO_DATO, "TEXTO": TIPO_DATO, "BOOLEANO": TIPO_DATO,
    "VERDADERO": LITERAL_LOGICO, "FALSO": LITERAL_LOGICO,
    "Y": OPERADOR_LOGICO, "O": OPERADOR_LOGICO, "NO": OPERADOR_LOGICO,
    "IGUAL": OPERADOR, "DISTINTO": OPERADOR, "MAYOR_IGUAL": OPERADOR, "MENOR_IGUAL": OPERADOR,
    "MAYOR": OPERADOR, "MENOR": OPERADOR, "ASIGNA": OPERADOR, "MAS": OPERADOR,
    "MENOS": OPERADOR, "POR": OPERADOR, "ENTRE": OPERADOR, "MODULO": OPERADOR,
    "PAR_IZQ": DELIMITADOR, "PAR_DER": DELIMITADOR, "LLAVE_IZQ": DELIMITADOR,
    "LLAVE_DER": DELIMITADOR, "COMA": DELIMITADOR, "PUNTO_COMA": DELIMITADOR,
    "DOS_PUNTOS": DELIMITADOR,
    "ENTERO_LIT": NUMERO_ENTERO, "DECIMAL_LIT": NUMERO_DECIMAL, "CADENA": CADENA,
    "IDENT": IDENTIFICADOR,
    "CADENA_SIN_CERRAR": ERROR, "CARACTER_INVALIDO": ERROR,
}

# Categorías que cuentan como "palabra reservada" al explicar un error sintáctico.
CATEGORIAS_RESERVADAS = {PALABRA_RESERVADA, TIPO_DATO, LITERAL_LOGICO, OPERADOR_LOGICO}

# Nombre en español de los tokens que no tienen un texto fijo.
NOMBRES_LEGIBLES = {
    "IDENT": "un identificador",
    "ENTERO_LIT": "un número entero",
    "DECIMAL_LIT": "un número decimal",
    "CADENA": "una cadena de texto",
    "EOF": "el fin del archivo",
}


@dataclass
class Token:
    """Un token reconocido por el analizador léxico."""

    tipo: str        # nombre simbólico en la gramática, por ejemplo IDENT
    categoria: str   # una de las categorías de arriba
    valor: str       # texto tal como aparece en el archivo fuente
    linea: int       # empieza en 1
    columna: int     # empieza en 1


def categoria_de(nombre_simbolico: str) -> str:
    return CATEGORIAS.get(nombre_simbolico, ERROR)


def es_reservada(nombre_simbolico: str) -> bool:
    return categoria_de(nombre_simbolico) in CATEGORIAS_RESERVADAS
