"""
symbol_table.py — Tabla de símbolos con ámbitos anidados.

Cada ámbito (global, función, bloque) tiene su propio diccionario de
símbolos y un enlace al ámbito que lo contiene. La búsqueda de un nombre
empieza en el ámbito actual y sube hasta el global.
"""

from dataclasses import dataclass, field
from typing import Optional

from utils import tabla_texto

# Clases de símbolo
VARIABLE = "variable"
PARAMETRO = "parametro"
FUNCION = "funcion"
ITERADOR = "iterador"     # variable de control de un ciclo 'para'


@dataclass
class Simbolo:
    nombre: str
    clase: str                      # VARIABLE, PARAMETRO, FUNCION o ITERADOR
    tipo: str                       # tipo de la variable o tipo de retorno
    linea: int
    columna: int
    ambito: str = ""                # nombre del ámbito donde se declaró
    nivel: int = 0                  # 0 = global, 1+ = local
    parametros: list = field(default_factory=list)   # [(nombre, tipo)] si es función
    nombre_py: str = ""             # nombre que tendrá en el código Python generado

    @property
    def es_global(self) -> bool:
        return self.nivel == 0

    def descripcion_tipo(self) -> str:
        if self.clase == FUNCION:
            params = ", ".join(tipo for _, tipo in self.parametros)
            return f"({params}) -> {self.tipo}"
        return self.tipo


class Ambito:
    def __init__(self, nombre: str, nivel: int, padre: Optional["Ambito"], clase: str = "global"):
        self.nombre = nombre
        self.nivel = nivel
        self.padre = padre
        self.clase = clase              # "global", "funcion" o "bloque"
        self.simbolos: dict[str, Simbolo] = {}


class TablaSimbolos:
    def __init__(self):
        self.ambito_global = Ambito("global", 0, None)
        self.actual = self.ambito_global
        self.historial: list[Simbolo] = []   # todos los símbolos, para mostrarlos al final

    # --- Ámbitos -------------------------------------------------------
    def abrir_ambito(self, nombre: str, clase: str = "bloque") -> None:
        self.actual = Ambito(nombre, self.actual.nivel + 1, self.actual, clase)

    def cerrar_ambito(self) -> None:
        self.actual = self.actual.padre

    # --- Símbolos ------------------------------------------------------
    def declarar(self, simbolo: Simbolo) -> bool:
        """Registra el símbolo en el ámbito actual. Devuelve False si ya existía ahí."""
        if simbolo.nombre in self.actual.simbolos:
            return False
        simbolo.ambito = self.actual.nombre
        simbolo.nivel = self.actual.nivel
        self.actual.simbolos[simbolo.nombre] = simbolo
        self.historial.append(simbolo)
        return True

    def buscar_en_actual(self, nombre: str) -> Optional[Simbolo]:
        return self.actual.simbolos.get(nombre)

    def buscar(self, nombre: str) -> Optional[Simbolo]:
        """Busca desde el ámbito actual hacia el global."""
        ambito = self.actual
        while ambito is not None:
            if nombre in ambito.simbolos:
                return ambito.simbolos[nombre]
            ambito = ambito.padre
        return None

    # --- Presentación --------------------------------------------------
    def como_texto(self) -> str:
        if not self.historial:
            return "(sin símbolos)"
        filas = [[s.nombre, s.clase, s.descripcion_tipo(), s.ambito, str(s.nivel), str(s.linea)]
                 for s in self.historial]
        return tabla_texto(["Nombre", "Clase", "Tipo", "Ámbito", "Nivel", "Línea"], filas)
