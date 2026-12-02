"""
executor.py — Ejecución del código Python generado.

Ejecuta el programa traducido, captura lo que imprime y convierte los
errores de Python en errores [EJECUCION] que señalan la línea del archivo
fuente PseudoPy (usando el mapa de líneas que produjo codegen.py).
"""

import contextlib
import io

from errors import EJECUCION, ReporteErrores

ARCHIVO_VIRTUAL = "<pseudopy>"     # nombre con el que se compila el código generado


def _linea_python(error: BaseException) -> int:
    """Línea del código generado donde ocurrió el error."""
    linea = 0
    traza = error.__traceback__
    while traza is not None:
        if traza.tb_frame.f_code.co_filename == ARCHIVO_VIRTUAL:
            linea = traza.tb_lineno
        traza = traza.tb_next
    return linea


def _describir(error: BaseException) -> str:
    if isinstance(error, ZeroDivisionError):
        return "División entre cero"
    if isinstance(error, RecursionError):
        return "Recursión demasiado profunda (la función se llama a sí misma sin terminar)"
    if isinstance(error, ValueError):
        return "Conversión inválida: el texto no representa un número"
    if isinstance(error, OverflowError):
        return "El resultado numérico es demasiado grande"
    return f"Error inesperado ({type(error).__name__}: {error})"


def ejecutar(codigo: str, mapa_lineas: dict, reporte: ReporteErrores):
    """
    Ejecuta el código generado.

    Devuelve (salida, exito): el texto que imprimió el programa y si terminó
    sin errores. Si falla, el error queda en el reporte.
    """
    salida = io.StringIO()
    entorno = {"__name__": "__pseudopy__"}
    try:
        programa = compile(codigo, ARCHIVO_VIRTUAL, "exec")
        with contextlib.redirect_stdout(salida):
            exec(programa, entorno)
    except Exception as error:      # cualquier fallo del programa del usuario
        linea_fuente = mapa_lineas.get(_linea_python(error), 0)
        reporte.reportar(EJECUCION, linea_fuente, 0, _describir(error))
        return salida.getvalue(), False
    return salida.getvalue(), True
