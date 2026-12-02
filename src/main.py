"""
main.py — Punto de entrada del compilador PseudoPy.

Une todas las fases en un solo flujo:

    archivo .txt
       -> análisis léxico      (lexer.py)
       -> análisis sintáctico  (parser.py + ast_builder.py)
       -> análisis semántico   (semantic_analyzer.py + symbol_table.py)
       -> optimización         (optimizer.py)
       -> generación de código (codegen.py)
       -> ejecución            (executor.py)

Si una fase encuentra errores, los reporta todos y el flujo se detiene ahí.

Uso:
    python src/main.py programa.txt
    python src/main.py programa.txt --tokens
    python src/main.py programa.txt --no-ejecutar -o salida.py.txt
"""

import argparse
import os
import sys
from dataclasses import dataclass, field

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import utils  # noqa: E402
from ast_builder import construir_ast  # noqa: E402
from ast_nodes import ast_como_texto, contar_nodos  # noqa: E402
from codegen import generar_python  # noqa: E402
from errors import EJECUCION, LEXICO, SEMANTICO, SINTACTICO, TIPOS, ReporteErrores  # noqa: E402
from executor import ejecutar  # noqa: E402
from lexer import analizar_lexico  # noqa: E402
from optimizer import Optimizador  # noqa: E402
from parser import analizar_sintaxis  # noqa: E402
from semantic_analyzer import AnalizadorSemantico  # noqa: E402

# Fases del flujo, en orden
FASE_LEXICA = "léxica"
FASE_SINTACTICA = "sintáctica"
FASE_SEMANTICA = "semántica"
FASE_GENERACION = "generación"
FASE_EJECUCION = "ejecución"


@dataclass
class Resultado:
    """Todo lo que produjo la compilación de un archivo."""

    nombre: str
    reporte: ReporteErrores = field(default_factory=ReporteErrores)
    tokens: list = field(default_factory=list)
    ast: object = None
    tabla: object = None
    plegadas: int = 0
    codigo: str = None
    mapa_lineas: dict = field(default_factory=dict)
    salida: str = None              # lo que imprimió el programa al ejecutarse
    fase: str = FASE_LEXICA         # última fase que se ejecutó
    exito: bool = False


def compilar(texto: str, nombre: str = "<entrada>", ejecutar_programa: bool = True) -> Resultado:
    """Ejecuta el flujo completo sobre el texto de un programa PseudoPy."""
    r = Resultado(nombre)

    # --- Fase 1: análisis léxico -------------------------------------
    flujo, r.tokens = analizar_lexico(texto, r.reporte)
    if r.reporte.hay_errores():
        return r

    # --- Fase 2: análisis sintáctico y AST ---------------------------
    r.fase = FASE_SINTACTICA
    arbol_antlr = analizar_sintaxis(flujo, r.reporte)
    if r.reporte.hay_errores():
        return r
    r.ast = construir_ast(arbol_antlr)

    # --- Fase 3: análisis semántico ----------------------------------
    r.fase = FASE_SEMANTICA
    identificadores = {t.valor for t in r.tokens if t.tipo == "IDENT"}
    analizador = AnalizadorSemantico(r.reporte, identificadores)
    r.tabla = analizador.analizar(r.ast)
    if r.reporte.hay_errores():
        return r

    # --- Fase 4: optimización y generación de código ------------------
    r.fase = FASE_GENERACION
    r.plegadas = Optimizador().optimizar(r.ast)
    r.codigo, r.mapa_lineas = generar_python(r.ast, os.path.basename(nombre))

    # --- Ejecución ----------------------------------------------------
    if ejecutar_programa:
        r.fase = FASE_EJECUCION
        r.salida, r.exito = ejecutar(r.codigo, r.mapa_lineas, r.reporte)
    else:
        r.exito = True
    return r


# ----------------------------------------------------------------------
# Presentación del resultado
# ----------------------------------------------------------------------
def _errores(resultado: Resultado, *fases: str) -> list[str]:
    errores = sorted(resultado.reporte.de_fase(*fases), key=lambda e: (e.linea, e.columna))
    return [str(e) for e in errores]


def _estado(cantidad: int) -> str:
    return "correcto" if cantidad == 0 else f"{cantidad} error(es)"


def formatear(r: Resultado, mostrar_tokens: bool = False, mostrar_ast: bool = True) -> str:
    """Construye el informe de compilación que se muestra en consola."""
    barra = "=" * 66
    s = [barra,
         " PseudoPy — Compilador de pseudocódigo en español a Python",
         f" Archivo: {r.nombre}",
         barra, ""]

    # --- Fase 1 ---
    s.append(utils.encabezado_fase("FASE 1: ANÁLISIS LÉXICO"))
    s.append(f"Tokens reconocidos: {len(r.tokens)}")
    if mostrar_tokens:
        filas = [[str(t.linea), str(t.columna), t.categoria, t.tipo, t.valor] for t in r.tokens]
        s.append(utils.tabla_texto(["Línea", "Col", "Categoría", "Token", "Valor"], filas))
    lexicos = _errores(r, LEXICO)
    s.extend(lexicos)
    s.append(f"Resultado: {_estado(len(lexicos))}")
    s.append("")

    # --- Fase 2 ---
    if r.fase != FASE_LEXICA:
        s.append(utils.encabezado_fase("FASE 2: ANÁLISIS SINTÁCTICO"))
        sintacticos = _errores(r, SINTACTICO)
        s.extend(sintacticos)
        if r.ast is not None:
            s.append(f"AST construido: {contar_nodos(r.ast)} nodos")
            if mostrar_ast:
                s.append(ast_como_texto(r.ast))
        s.append(f"Resultado: {_estado(len(sintacticos))}")
        s.append("")

    # --- Fase 3 ---
    if r.tabla is not None:
        s.append(utils.encabezado_fase("FASE 3: ANÁLISIS SEMÁNTICO"))
        s.append("Tabla de símbolos:")
        s.append(r.tabla.como_texto())
        semanticos = _errores(r, SEMANTICO)
        de_tipos = _errores(r, TIPOS)
        if semanticos or de_tipos:
            s.append("")
            s.extend(_errores(r, SEMANTICO, TIPOS))
        s.append(f"Verificación de alcance y funciones: {_estado(len(semanticos))}")
        s.append(f"Verificación de tipos: {_estado(len(de_tipos))}")
        s.append("")

    # --- Fase 4 ---
    if r.codigo is not None:
        s.append(utils.encabezado_fase("FASE 4: GENERACIÓN DE CÓDIGO"))
        s.append(f"Optimización: {r.plegadas} expresión(es) constante(s) resuelta(s) al compilar")
        s.append("Código Python generado:")
        s.append("-" * 66)
        s.append(r.codigo.rstrip("\n"))
        s.append("-" * 66)
        s.append("")

    # --- Ejecución ---
    if r.salida is not None:
        s.append(utils.encabezado_fase("EJECUCIÓN"))
        s.append("Salida del programa:")
        if r.salida:
            s.append(r.salida.rstrip("\n"))
        else:
            s.append("(el programa no imprimió nada)")
        s.extend(_errores(r, EJECUCION))
        s.append("")

    # --- Resumen ---
    total = r.reporte.total()
    if total == 0:
        if r.salida is not None:
            s.append("Compilación y ejecución correctas. Código de salida: 0")
        else:
            s.append("Compilación correcta. Código de salida: 0")
    elif r.fase == FASE_EJECUCION:
        s.append(f"Ejecución interrumpida con {total} error(es). Código de salida: 1")
    else:
        s.append(f"Compilación fallida con {total} error(es) en la fase {r.fase}. "
                 f"Código de salida: 1")
    return "\n".join(s) + "\n"


# ----------------------------------------------------------------------
# Línea de comandos
# ----------------------------------------------------------------------
def main(argumentos=None) -> int:
    utils.configurar_salida_utf8()
    analizador = argparse.ArgumentParser(
        prog="main.py",
        description="Compilador PseudoPy: traduce pseudocódigo en español a Python y lo ejecuta.")
    analizador.add_argument("archivo", help="archivo fuente PseudoPy (.txt)")
    analizador.add_argument("--tokens", action="store_true", help="mostrar la tabla de tokens")
    analizador.add_argument("--sin-ast", action="store_true", help="no mostrar el árbol AST")
    analizador.add_argument("--no-ejecutar", action="store_true",
                            help="solo traducir, sin ejecutar el código generado")
    analizador.add_argument("-o", "--salida", metavar="ARCHIVO",
                            help="guardar el código Python generado en ARCHIVO")
    opciones = analizador.parse_args(argumentos)

    try:
        texto = utils.leer_archivo(opciones.archivo)
    except OSError as error:
        print(f"No se pudo leer el archivo '{opciones.archivo}': {error.strerror}")
        return 1
    except UnicodeDecodeError:
        print(f"El archivo '{opciones.archivo}' no está guardado en UTF-8.")
        return 1

    resultado = compilar(texto, opciones.archivo, ejecutar_programa=not opciones.no_ejecutar)
    print(formatear(resultado, opciones.tokens, not opciones.sin_ast), end="")

    if opciones.salida and resultado.codigo is not None:
        utils.escribir_archivo(opciones.salida, resultado.codigo)
        print(f"Código generado guardado en: {opciones.salida}")

    return 0 if resultado.exito else 1


if __name__ == "__main__":
    sys.exit(main())
