"""
utils.py — Funciones de utilidad compartidas por los módulos del compilador.
"""

import os
import sys

# Carpeta raíz del proyecto (la que contiene src/, grammar/, generated/...).
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARPETA_GENERADOS = os.path.join(RAIZ, "generated")


def preparar_rutas() -> None:
    """Permite importar los archivos que ANTLR generó en generated/."""
    if CARPETA_GENERADOS not in sys.path:
        sys.path.insert(0, CARPETA_GENERADOS)


def configurar_salida_utf8() -> None:
    """Hace que la consola y los archivos redirigidos usen UTF-8 (acentos, ñ)."""
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def leer_archivo(ruta: str) -> str:
    """Lee un archivo fuente como texto UTF-8 (acepta BOM)."""
    with open(ruta, "r", encoding="utf-8-sig") as archivo:
        return archivo.read()


def escribir_archivo(ruta: str, contenido: str) -> None:
    """Escribe texto UTF-8, creando la carpeta si no existe."""
    carpeta = os.path.dirname(os.path.abspath(ruta))
    os.makedirs(carpeta, exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="\n") as archivo:
        archivo.write(contenido)


def encabezado_fase(titulo: str) -> str:
    return f"=== {titulo} ==="


def dibujar_arbol(etiqueta: str, hijos: list, prefijo: str = "", es_raiz: bool = True,
                  es_ultimo: bool = True) -> list[str]:
    """
    Convierte un árbol (etiqueta, [hijos]) en líneas de texto con ramas.

    Cada hijo es una tupla (etiqueta, [hijos]).
    """
    if es_raiz:
        lineas = [etiqueta]
        nuevo_prefijo = ""
    else:
        rama = "└── " if es_ultimo else "├── "
        lineas = [prefijo + rama + etiqueta]
        nuevo_prefijo = prefijo + ("    " if es_ultimo else "│   ")
    for indice, (sub_etiqueta, sub_hijos) in enumerate(hijos):
        lineas.extend(
            dibujar_arbol(sub_etiqueta, sub_hijos, nuevo_prefijo, False, indice == len(hijos) - 1)
        )
    return lineas


def tabla_texto(encabezados: list[str], filas: list[list[str]]) -> str:
    """Dibuja una tabla de texto con columnas alineadas."""
    anchos = [len(h) for h in encabezados]
    for fila in filas:
        for i, celda in enumerate(fila):
            anchos[i] = max(anchos[i], len(str(celda)))

    def formatear(fila):
        return "  ".join(str(celda).ljust(anchos[i]) for i, celda in enumerate(fila)).rstrip()

    lineas = [formatear(encabezados), "  ".join("-" * a for a in anchos)]
    lineas.extend(formatear(fila) for fila in filas)
    return "\n".join(lineas)
