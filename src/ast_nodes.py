"""
ast_nodes.py — Nodos del Árbol de Sintaxis Abstracta (AST) de PseudoPy.

El árbol de derivación de ANTLR contiene un nodo por cada regla de la
gramática. El AST es una versión reducida: conserva solo lo que importa
para el análisis semántico y la generación de código.

Todos los nodos guardan la línea y la columna donde aparecen en el fuente.
Los nodos de expresión guardan además su tipo, que anota el análisis
semántico ("AST anotado").
"""

from dataclasses import dataclass, field
from typing import Any, Optional

from utils import dibujar_arbol

# Tipos del lenguaje
ENTERO = "entero"
DECIMAL = "decimal"
TEXTO = "texto"
BOOLEANO = "booleano"
VACIO = "vacio"      # función que no devuelve valor
ERROR = "error"      # expresión con error; evita mensajes en cascada


@dataclass(kw_only=True)
class Nodo:
    linea: int = 0
    columna: int = 0


# ----------------------------------------------------------------------
# Expresiones
# ----------------------------------------------------------------------
@dataclass(kw_only=True)
class Expresion(Nodo):
    tipo: Optional[str] = None      # lo anota el análisis semántico


@dataclass
class Literal(Expresion):
    valor: Any                      # int, float, str o bool


@dataclass
class Identificador(Expresion):
    nombre: str
    simbolo: Any = None             # entrada de la tabla de símbolos


@dataclass
class Binaria(Expresion):
    operador: str                   # + - * / % == != < > <= >= y o
    izquierda: Expresion
    derecha: Expresion


@dataclass
class Unaria(Expresion):
    operador: str                   # - no
    operando: Expresion


@dataclass
class Llamada(Expresion):
    nombre: str
    argumentos: list
    simbolo: Any = None             # función declarada por el usuario
    predefinida: bool = False       # aTexto, aEntero, aDecimal, longitud


@dataclass
class Promocion(Expresion):
    """Conversión implícita de entero a decimal. La inserta el análisis semántico."""
    expresion: Expresion


# ----------------------------------------------------------------------
# Sentencias y declaraciones
# ----------------------------------------------------------------------
@dataclass
class Bloque(Nodo):
    sentencias: list


@dataclass
class Parametro(Nodo):
    nombre: str
    tipo: str
    simbolo: Any = None


@dataclass
class DeclFuncion(Nodo):
    nombre: str
    parametros: list
    tipo_retorno: str               # VACIO si no se declaró
    cuerpo: Bloque
    simbolo: Any = None
    globales_asignadas: set = field(default_factory=set)


@dataclass
class DeclVariable(Nodo):
    nombre: str
    tipo: str
    inicial: Optional[Expresion]
    simbolo: Any = None


@dataclass
class Asignacion(Nodo):
    nombre: str
    valor: Expresion
    simbolo: Any = None


@dataclass
class Si(Nodo):
    condicion: Expresion
    entonces: Bloque
    sino: Any = None                # Bloque, otro Si (sino si) o None


@dataclass
class Mientras(Nodo):
    condicion: Expresion
    cuerpo: Bloque


@dataclass
class Para(Nodo):
    variable: str
    inicio: Expresion
    fin: Expresion
    cuerpo: Bloque
    simbolo: Any = None


@dataclass
class Retornar(Nodo):
    valor: Optional[Expresion]


@dataclass
class Escribir(Nodo):
    argumentos: list


@dataclass
class SentenciaLlamada(Nodo):
    llamada: Llamada


@dataclass
class Programa(Nodo):
    declaraciones: list


# ----------------------------------------------------------------------
# Representación del AST como texto
# ----------------------------------------------------------------------
def _con_tipo(etiqueta: str, nodo: Expresion) -> str:
    return f"{etiqueta}  : {nodo.tipo}" if nodo.tipo else etiqueta


def _literal_texto(valor) -> str:
    if isinstance(valor, bool):
        return "verdadero" if valor else "falso"
    if isinstance(valor, str):
        return '"' + valor.replace("\n", "\\n") + '"'
    return str(valor)


def a_arbol(nodo) -> tuple:
    """Convierte un nodo en la tupla (etiqueta, [hijos]) que usa dibujar_arbol."""
    if isinstance(nodo, Programa):
        return ("Programa", [a_arbol(d) for d in nodo.declaraciones])
    if isinstance(nodo, DeclFuncion):
        params = ", ".join(f"{p.nombre}: {p.tipo}" for p in nodo.parametros)
        retorno = "" if nodo.tipo_retorno == VACIO else f": {nodo.tipo_retorno}"
        return (f"Funcion {nodo.nombre}({params}){retorno}",
                [a_arbol(s) for s in nodo.cuerpo.sentencias])
    if isinstance(nodo, Bloque):
        return ("Bloque", [a_arbol(s) for s in nodo.sentencias])
    if isinstance(nodo, DeclVariable):
        hijos = [a_arbol(nodo.inicial)] if nodo.inicial is not None else []
        return (f"DeclVariable {nodo.nombre}: {nodo.tipo}", hijos)
    if isinstance(nodo, Asignacion):
        return (f"Asignacion {nodo.nombre}", [a_arbol(nodo.valor)])
    if isinstance(nodo, Si):
        hijos = [("Condicion", [a_arbol(nodo.condicion)]),
                 ("Entonces", [a_arbol(s) for s in nodo.entonces.sentencias])]
        if isinstance(nodo.sino, Si):
            hijos.append(("Sino", [a_arbol(nodo.sino)]))
        elif nodo.sino is not None:
            hijos.append(("Sino", [a_arbol(s) for s in nodo.sino.sentencias]))
        return ("Si", hijos)
    if isinstance(nodo, Mientras):
        return ("Mientras", [("Condicion", [a_arbol(nodo.condicion)]),
                             ("Cuerpo", [a_arbol(s) for s in nodo.cuerpo.sentencias])])
    if isinstance(nodo, Para):
        return (f"Para {nodo.variable}", [("Desde", [a_arbol(nodo.inicio)]),
                                          ("Hasta", [a_arbol(nodo.fin)]),
                                          ("Cuerpo", [a_arbol(s) for s in nodo.cuerpo.sentencias])])
    if isinstance(nodo, Retornar):
        return ("Retornar", [a_arbol(nodo.valor)] if nodo.valor is not None else [])
    if isinstance(nodo, Escribir):
        return ("Escribir", [a_arbol(a) for a in nodo.argumentos])
    if isinstance(nodo, SentenciaLlamada):
        return a_arbol(nodo.llamada)
    if isinstance(nodo, Literal):
        return (_con_tipo(f"Literal {_literal_texto(nodo.valor)}", nodo), [])
    if isinstance(nodo, Identificador):
        return (_con_tipo(f"Identificador {nodo.nombre}", nodo), [])
    if isinstance(nodo, Binaria):
        return (_con_tipo(f"Binaria {nodo.operador}", nodo),
                [a_arbol(nodo.izquierda), a_arbol(nodo.derecha)])
    if isinstance(nodo, Unaria):
        return (_con_tipo(f"Unaria {nodo.operador}", nodo), [a_arbol(nodo.operando)])
    if isinstance(nodo, Llamada):
        return (_con_tipo(f"Llamada {nodo.nombre}", nodo), [a_arbol(a) for a in nodo.argumentos])
    if isinstance(nodo, Promocion):
        return (_con_tipo("Promocion entero→decimal", nodo), [a_arbol(nodo.expresion)])
    return (type(nodo).__name__, [])


def ast_como_texto(nodo) -> str:
    etiqueta, hijos = a_arbol(nodo)
    return "\n".join(dibujar_arbol(etiqueta, hijos))


def contar_nodos(nodo) -> int:
    _, hijos = a_arbol(nodo)

    def contar(lista):
        return sum(1 + contar(sub) for _, sub in lista)

    return 1 + contar(hijos)
