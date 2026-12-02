"""
errors.py — Manejo unificado de errores del compilador PseudoPy.

Todas las fases (léxica, sintáctica, semántica, tipos y ejecución) reportan
sus errores aquí, con el mismo formato:

    [FASE] Línea L, Columna C: descripción
"""

from dataclasses import dataclass

# Nombres de fase que aparecen en los mensajes.
LEXICO = "LEXICO"
SINTACTICO = "SINTACTICO"
SEMANTICO = "SEMANTICO"
TIPOS = "TIPOS"
EJECUCION = "EJECUCION"


@dataclass
class ErrorCompilacion:
    """Un error detectado en cualquier fase del compilador."""

    fase: str       # LEXICO, SINTACTICO, SEMANTICO, TIPOS o EJECUCION
    linea: int      # línea del archivo fuente (empieza en 1)
    columna: int    # columna del archivo fuente (empieza en 1; 0 = desconocida)
    mensaje: str    # descripción en español

    def __str__(self) -> str:
        if self.columna > 0:
            return f"[{self.fase}] Línea {self.linea}, Columna {self.columna}: {self.mensaje}"
        if self.linea > 0:
            return f"[{self.fase}] Línea {self.linea}: {self.mensaje}"
        return f"[{self.fase}] {self.mensaje}"


class ReporteErrores:
    """Acumula los errores de todas las fases en una sola lista."""

    def __init__(self):
        self.errores: list[ErrorCompilacion] = []

    def reportar(self, fase: str, linea: int, columna: int, mensaje: str) -> None:
        self.errores.append(ErrorCompilacion(fase, linea, columna, mensaje))

    def hay_errores(self) -> bool:
        return len(self.errores) > 0

    def total(self) -> int:
        return len(self.errores)

    def de_fase(self, *fases: str) -> list[ErrorCompilacion]:
        return [e for e in self.errores if e.fase in fases]

    def ordenados(self) -> list[ErrorCompilacion]:
        """Errores ordenados por posición en el archivo fuente."""
        return sorted(self.errores, key=lambda e: (e.linea, e.columna))

    def como_texto(self) -> str:
        return "\n".join(str(e) for e in self.ordenados())
