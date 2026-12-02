"""
semantic_analyzer.py — Fase 3: análisis semántico.

Recorre el AST y verifica lo que la gramática no puede expresar:

  Alcance      variables y funciones declaradas antes de usarse, sin
               duplicados en un mismo ámbito.
  Funciones    número y tipo de argumentos, tipo de retorno, que no se
               les asigne un valor.
  Tipos        operaciones, condiciones, asignaciones y retornos con
               tipos compatibles (entero, decimal, texto, booleano).

El resultado es el AST anotado (cada expresión conoce su tipo y cada
nombre apunta a su símbolo) y la tabla de símbolos.

Los errores de alcance y de funciones se reportan como [SEMANTICO]; los
de compatibilidad de tipos, como [TIPOS].
"""

import builtins
import keyword

import ast_nodes as ast
from ast_nodes import BOOLEANO, DECIMAL, ENTERO, ERROR, TEXTO, VACIO
from errors import SEMANTICO, TIPOS, ReporteErrores
from symbol_table import FUNCION, ITERADOR, PARAMETRO, VARIABLE, Simbolo, TablaSimbolos

NUMERICOS = {ENTERO, DECIMAL}

# Funciones predefinidas: nombre -> (tipos que acepta su único argumento, tipo de retorno)
PREDEFINIDAS = {
    "aTexto": ({ENTERO, DECIMAL, TEXTO, BOOLEANO}, TEXTO),
    "aEntero": ({ENTERO, DECIMAL, TEXTO}, ENTERO),
    "aDecimal": ({ENTERO, DECIMAL, TEXTO}, DECIMAL),
    "longitud": ({TEXTO}, ENTERO),
}

# Nombres que ya significan algo en Python; si el usuario los usa se les agrega "_".
_RESERVADAS_PY = set(keyword.kwlist) | set(keyword.softkwlist) | set(dir(builtins))


def _t(tipo: str) -> str:
    """Nombre de un tipo para los mensajes."""
    return tipo.upper()


class AnalizadorSemantico:
    def __init__(self, reporte: ReporteErrores, identificadores=frozenset()):
        self.reporte = reporte
        self.tabla = TablaSimbolos()
        self.funcion_actual: ast.DeclFuncion | None = None
        # Para elegir nombres Python que no choquen con nada:
        self._identificadores_fuente = set(identificadores)
        self._nombres_py_usados: set[str] = set()
        self._globales_usadas: set[str] = set()   # globales que usa la función actual

    # ------------------------------------------------------------------
    # Entrada
    # ------------------------------------------------------------------
    def analizar(self, programa: ast.Programa) -> TablaSimbolos:
        for declaracion in programa.declaraciones:
            self._sentencia(declaracion)
        return self.tabla

    # ------------------------------------------------------------------
    # Utilidades
    # ------------------------------------------------------------------
    def _error(self, fase: str, nodo: ast.Nodo, mensaje: str) -> None:
        self.reporte.reportar(fase, nodo.linea, nodo.columna, mensaje)

    def _nombre_py(self, nombre: str, renombrar: bool) -> str:
        """Nombre del símbolo en el código Python generado."""
        base = nombre + "_" if nombre in _RESERVADAS_PY else nombre
        if renombrar:
            k = 2
            while (f"{base}_{k}" in self._nombres_py_usados
                   or f"{base}_{k}" in self._identificadores_fuente):
                k += 1
            base = f"{base}_{k}"
        self._nombres_py_usados.add(base)
        return base

    def _debe_renombrar(self, visible: Simbolo | None) -> bool:
        """
        PseudoPy tiene ámbito de bloque y Python no. Si una variable nueva
        oculta a otra que sigue visible, se le da otro nombre en Python para
        que ambas conserven su valor.
        """
        if visible is None:
            return False
        if self.tabla.actual.clase == "bloque":
            return True
        # Ámbito de función: solo choca si la función ya usó la global homónima.
        return visible.nombre in self._globales_usadas

    def _nombre_disponible(self, nodo: ast.Nodo, nombre: str) -> bool:
        """Un nombre de variable no puede coincidir con el de una función."""
        if nombre in PREDEFINIDAS:
            self._error(SEMANTICO, nodo,
                        f"'{nombre}' es una función predefinida y no puede usarse como nombre de variable")
            return False
        visible = self.tabla.buscar(nombre)
        if visible is not None and visible.clase == FUNCION:
            self._error(SEMANTICO, nodo,
                        f"'{nombre}' ya está declarado como función (línea {visible.linea}) "
                        f"y no puede usarse como nombre de variable")
            return False
        return True

    def _ajustar(self, expr: ast.Expresion, destino: str, mensaje) -> ast.Expresion:
        """
        Verifica que expr pueda guardarse en algo de tipo 'destino'.
        Si es un entero que va a un decimal, inserta el nodo Promocion.
        'mensaje' recibe el tipo encontrado y devuelve el texto del error.
        """
        encontrado = expr.tipo
        if encontrado == ERROR or encontrado == destino:
            return expr
        if destino == DECIMAL and encontrado == ENTERO:
            return ast.Promocion(expr, tipo=DECIMAL, linea=expr.linea, columna=expr.columna)
        self._error(TIPOS, expr, mensaje(_t(encontrado)))
        return expr

    # ------------------------------------------------------------------
    # Sentencias y declaraciones
    # ------------------------------------------------------------------
    def _sentencia(self, nodo) -> None:
        metodo = getattr(self, "_s_" + type(nodo).__name__)
        metodo(nodo)

    def _bloque(self, bloque: ast.Bloque, nombre_ambito: str) -> None:
        self.tabla.abrir_ambito(nombre_ambito, "bloque")
        for sentencia in bloque.sentencias:
            self._sentencia(sentencia)
        self.tabla.cerrar_ambito()

    def _s_DeclFuncion(self, nodo: ast.DeclFuncion) -> None:
        simbolo = Simbolo(nodo.nombre, FUNCION, nodo.tipo_retorno, nodo.linea, nodo.columna,
                          parametros=[(p.nombre, p.tipo) for p in nodo.parametros])
        previo = self.tabla.buscar_en_actual(nodo.nombre)
        if nodo.nombre in PREDEFINIDAS:
            self._error(SEMANTICO, nodo,
                        f"'{nodo.nombre}' es una función predefinida del lenguaje y no se puede redefinir")
            simbolo.nombre_py = nodo.nombre
        elif previo is not None:
            self._error(SEMANTICO, nodo,
                        f"El nombre '{nodo.nombre}' ya está declarado como {previo.clase} "
                        f"en la línea {previo.linea}")
            simbolo.nombre_py = previo.nombre_py
        else:
            simbolo.nombre_py = self._nombre_py(nodo.nombre, renombrar=False)
            # Se registra antes de analizar el cuerpo para permitir la recursión.
            self.tabla.declarar(simbolo)
        nodo.simbolo = simbolo

        self.tabla.abrir_ambito(f"funcion {nodo.nombre}", "funcion")
        self.funcion_actual = nodo
        self._globales_usadas = set()

        for parametro in nodo.parametros:
            sim = Simbolo(parametro.nombre, PARAMETRO, parametro.tipo,
                          parametro.linea, parametro.columna)
            sim.nombre_py = self._nombre_py(parametro.nombre, renombrar=False)
            parametro.simbolo = sim
            if not self._nombre_disponible(parametro, parametro.nombre):
                continue
            if not self.tabla.declarar(sim):
                self._error(SEMANTICO, parametro,
                            f"Parámetro '{parametro.nombre}' repetido en la función '{nodo.nombre}'")

        for sentencia in nodo.cuerpo.sentencias:
            self._sentencia(sentencia)

        if nodo.tipo_retorno != VACIO and not self._retorna_siempre(nodo.cuerpo.sentencias):
            self._error(SEMANTICO, nodo,
                        f"La función '{nodo.nombre}' debe retornar un valor de tipo "
                        f"{_t(nodo.tipo_retorno)} en todos sus caminos")

        self.tabla.cerrar_ambito()
        self.funcion_actual = None

    def _retorna_siempre(self, sentencias: list) -> bool:
        """¿Toda ejecución de esta lista de sentencias termina en 'retornar'?"""
        for sentencia in sentencias:
            if isinstance(sentencia, ast.Retornar):
                return True
            if isinstance(sentencia, ast.Si) and self._si_retorna(sentencia):
                return True
        return False

    def _si_retorna(self, nodo: ast.Si) -> bool:
        if nodo.sino is None:
            return False
        if isinstance(nodo.sino, ast.Si):
            otra_rama = self._si_retorna(nodo.sino)
        else:
            otra_rama = self._retorna_siempre(nodo.sino.sentencias)
        return otra_rama and self._retorna_siempre(nodo.entonces.sentencias)

    def _s_DeclVariable(self, nodo: ast.DeclVariable) -> None:
        # El valor inicial se analiza antes de declarar la variable:
        # en  var x: entero = x + 1;  la x de la derecha aún no existe.
        if nodo.inicial is not None:
            self._valor(nodo.inicial)

        if self._nombre_disponible(nodo, nodo.nombre):
            previo = self.tabla.buscar_en_actual(nodo.nombre)
            if previo is not None:
                self._error(SEMANTICO, nodo,
                            f"La variable '{nodo.nombre}' ya está declarada en este ámbito "
                            f"(línea {previo.linea})")
                nodo.simbolo = previo
            else:
                visible = self.tabla.buscar(nodo.nombre)
                simbolo = Simbolo(nodo.nombre, VARIABLE, nodo.tipo, nodo.linea, nodo.columna)
                simbolo.nombre_py = self._nombre_py(nodo.nombre, self._debe_renombrar(visible))
                self.tabla.declarar(simbolo)
                nodo.simbolo = simbolo

        if nodo.inicial is not None:
            nodo.inicial = self._ajustar(
                nodo.inicial, nodo.tipo,
                lambda encontrado: f"No se puede inicializar la variable '{nodo.nombre}' de tipo "
                                   f"{_t(nodo.tipo)} con un valor de tipo {encontrado}")

    def _s_Asignacion(self, nodo: ast.Asignacion) -> None:
        self._valor(nodo.valor)
        simbolo = self.tabla.buscar(nodo.nombre)

        if simbolo is None:
            if nodo.nombre in PREDEFINIDAS:
                self._error(SEMANTICO, nodo,
                            f"No se puede asignar un valor a '{nodo.nombre}' porque es una función predefinida")
            else:
                self._error(SEMANTICO, nodo, f"Variable '{nodo.nombre}' no declarada")
            return
        if simbolo.clase == FUNCION:
            self._error(SEMANTICO, nodo,
                        f"No se puede asignar un valor a '{nodo.nombre}' porque es una función")
            return
        if simbolo.clase == ITERADOR:
            self._error(SEMANTICO, nodo,
                        f"No se puede modificar '{nodo.nombre}' porque es la variable de control "
                        f"de un ciclo 'para'")
            return

        nodo.simbolo = simbolo
        if simbolo.es_global and self.funcion_actual is not None:
            self._globales_usadas.add(simbolo.nombre)
            # Python necesita la sentencia 'global' para modificar una global.
            self.funcion_actual.globales_asignadas.add(simbolo.nombre_py)

        nodo.valor = self._ajustar(
            nodo.valor, simbolo.tipo,
            lambda encontrado: f"No se puede asignar un valor de tipo {encontrado} a la variable "
                               f"'{nodo.nombre}' de tipo {_t(simbolo.tipo)}")

    def _condicion(self, expr: ast.Expresion, sentencia: str) -> None:
        tipo = self._valor(expr)
        if tipo not in (BOOLEANO, ERROR):
            self._error(TIPOS, expr,
                        f"La condición de '{sentencia}' debe ser de tipo BOOLEANO, pero es {_t(tipo)}")

    def _s_Si(self, nodo: ast.Si) -> None:
        self._condicion(nodo.condicion, "si")
        self._bloque(nodo.entonces, f"si (línea {nodo.linea})")
        if isinstance(nodo.sino, ast.Si):
            self._s_Si(nodo.sino)
        elif nodo.sino is not None:
            self._bloque(nodo.sino, f"sino (línea {nodo.sino.linea})")

    def _s_Mientras(self, nodo: ast.Mientras) -> None:
        self._condicion(nodo.condicion, "mientras")
        self._bloque(nodo.cuerpo, f"mientras (línea {nodo.linea})")

    def _s_Para(self, nodo: ast.Para) -> None:
        for expr, nombre in ((nodo.inicio, "inicial"), (nodo.fin, "final")):
            tipo = self._valor(expr)
            if tipo not in (ENTERO, ERROR):
                self._error(TIPOS, expr,
                            f"El valor {nombre} del ciclo 'para' debe ser de tipo ENTERO, "
                            f"pero es {_t(tipo)}")

        disponible = self._nombre_disponible(nodo, nodo.variable)
        visible = self.tabla.buscar(nodo.variable)
        self.tabla.abrir_ambito(f"para (línea {nodo.linea})", "bloque")
        if disponible:
            simbolo = Simbolo(nodo.variable, ITERADOR, ENTERO, nodo.linea, nodo.columna)
            simbolo.nombre_py = self._nombre_py(nodo.variable, renombrar=visible is not None)
            self.tabla.declarar(simbolo)
            nodo.simbolo = simbolo
        for sentencia in nodo.cuerpo.sentencias:
            self._sentencia(sentencia)
        self.tabla.cerrar_ambito()

    def _s_Retornar(self, nodo: ast.Retornar) -> None:
        if nodo.valor is not None:
            self._valor(nodo.valor)

        if self.funcion_actual is None:
            self._error(SEMANTICO, nodo, "'retornar' solo puede usarse dentro de una función")
            return

        funcion = self.funcion_actual
        if nodo.valor is None:
            if funcion.tipo_retorno != VACIO:
                self._error(TIPOS, nodo,
                            f"Retorno de tipo incorrecto en '{funcion.nombre}': se esperaba "
                            f"{_t(funcion.tipo_retorno)} y 'retornar' no devuelve ningún valor")
            return
        if funcion.tipo_retorno == VACIO:
            self._error(TIPOS, nodo.valor,
                        f"La función '{funcion.nombre}' no declara tipo de retorno, "
                        f"así que no puede retornar un valor")
            return
        nodo.valor = self._ajustar(
            nodo.valor, funcion.tipo_retorno,
            lambda encontrado: f"Retorno de tipo incorrecto en '{funcion.nombre}': se esperaba "
                               f"{_t(funcion.tipo_retorno)} y se encontró {encontrado}")

    def _s_Escribir(self, nodo: ast.Escribir) -> None:
        for argumento in nodo.argumentos:
            self._valor(argumento)

    def _s_SentenciaLlamada(self, nodo: ast.SentenciaLlamada) -> None:
        # Como sentencia sí se permite llamar a una función sin valor de retorno.
        self._expr(nodo.llamada)

    # ------------------------------------------------------------------
    # Expresiones: cada método devuelve el tipo y lo anota en el nodo
    # ------------------------------------------------------------------
    def _valor(self, expr: ast.Expresion) -> str:
        """Analiza una expresión que debe producir un valor."""
        tipo = self._expr(expr)
        if tipo == VACIO:
            self._error(TIPOS, expr,
                        f"La función '{expr.nombre}' no devuelve ningún valor "
                        f"y no puede usarse dentro de una expresión")
            expr.tipo = ERROR
            return ERROR
        return tipo

    def _expr(self, expr: ast.Expresion) -> str:
        metodo = getattr(self, "_e_" + type(expr).__name__)
        expr.tipo = metodo(expr)
        return expr.tipo

    def _e_Literal(self, nodo: ast.Literal) -> str:
        if isinstance(nodo.valor, bool):
            return BOOLEANO
        if isinstance(nodo.valor, int):
            return ENTERO
        if isinstance(nodo.valor, float):
            return DECIMAL
        return TEXTO

    def _e_Identificador(self, nodo: ast.Identificador) -> str:
        simbolo = self.tabla.buscar(nodo.nombre)
        if simbolo is None:
            if nodo.nombre in PREDEFINIDAS:
                self._error(SEMANTICO, nodo,
                            f"'{nodo.nombre}' es una función; para usarla hay que llamarla con paréntesis")
            else:
                self._error(SEMANTICO, nodo, f"Variable '{nodo.nombre}' no declarada")
            return ERROR
        if simbolo.clase == FUNCION:
            self._error(SEMANTICO, nodo,
                        f"'{nodo.nombre}' es una función; para usarla hay que llamarla con paréntesis")
            return ERROR
        nodo.simbolo = simbolo
        if simbolo.es_global and self.funcion_actual is not None:
            self._globales_usadas.add(simbolo.nombre)
        return simbolo.tipo

    def _e_Unaria(self, nodo: ast.Unaria) -> str:
        tipo = self._valor(nodo.operando)
        if tipo == ERROR:
            return ERROR
        if nodo.operador == "-":
            if tipo in NUMERICOS:
                return tipo
            self._error(TIPOS, nodo, f"No se puede aplicar '-' a un valor de tipo {_t(tipo)}")
            return ERROR
        # operador 'no'
        if tipo == BOOLEANO:
            return BOOLEANO
        self._error(TIPOS, nodo, f"El operador 'no' requiere un valor BOOLEANO, pero recibió {_t(tipo)}")
        return ERROR

    def _e_Binaria(self, nodo: ast.Binaria) -> str:
        izq = self._valor(nodo.izquierda)
        der = self._valor(nodo.derecha)
        op = nodo.operador

        # División entre un cero escrito literalmente: se detecta al compilar.
        if op in ("/", "%") and isinstance(nodo.derecha, ast.Literal) \
                and not isinstance(nodo.derecha.valor, bool) and nodo.derecha.valor == 0:
            self._error(SEMANTICO, nodo, "División entre cero")
            return ERROR

        if ERROR in (izq, der):
            return ERROR

        ambos_numericos = izq in NUMERICOS and der in NUMERICOS

        if op in ("+", "-", "*", "/"):
            if ambos_numericos:
                return DECIMAL if DECIMAL in (izq, der) else ENTERO
            if op == "+" and izq == TEXTO and der == TEXTO:
                return TEXTO
            pista = ""
            if op == "+" and TEXTO in (izq, der):
                pista = " (use aTexto() para convertir el valor a texto)"
            self._error(TIPOS, nodo, f"No se puede aplicar '{op}' entre {_t(izq)} y {_t(der)}{pista}")
            return ERROR

        if op == "%":
            if izq == ENTERO and der == ENTERO:
                return ENTERO
            self._error(TIPOS, nodo,
                        f"El operador '%' solo admite operandos ENTERO, pero recibió {_t(izq)} y {_t(der)}")
            return ERROR

        if op in ("<", ">", "<=", ">="):
            if ambos_numericos or (izq == TEXTO and der == TEXTO):
                return BOOLEANO
            self._error(TIPOS, nodo, f"No se puede comparar {_t(izq)} con {_t(der)} usando '{op}'")
            return ERROR

        if op in ("==", "!="):
            if ambos_numericos or izq == der:
                return BOOLEANO
            self._error(TIPOS, nodo, f"No se puede comparar {_t(izq)} con {_t(der)} usando '{op}'")
            return ERROR

        # operadores lógicos 'y' / 'o'
        if izq == BOOLEANO and der == BOOLEANO:
            return BOOLEANO
        self._error(TIPOS, nodo,
                    f"El operador '{op}' requiere operandos BOOLEANO, pero recibió {_t(izq)} y {_t(der)}")
        return ERROR

    def _e_Llamada(self, nodo: ast.Llamada) -> str:
        for argumento in nodo.argumentos:
            self._valor(argumento)
        recibidos = len(nodo.argumentos)

        simbolo = self.tabla.buscar(nodo.nombre)

        # --- Función predefinida ---
        if simbolo is None and nodo.nombre in PREDEFINIDAS:
            nodo.predefinida = True
            aceptados, retorno = PREDEFINIDAS[nodo.nombre]
            if recibidos != 1:
                self._error(SEMANTICO, nodo,
                            f"La función '{nodo.nombre}' espera 1 argumento, pero recibió {recibidos}")
                return retorno
            tipo = nodo.argumentos[0].tipo
            if tipo != ERROR and tipo not in aceptados:
                self._error(TIPOS, nodo.argumentos[0],
                            f"La función '{nodo.nombre}' no acepta un argumento de tipo {_t(tipo)}")
            return retorno

        # --- Función del usuario ---
        if simbolo is None:
            self._error(SEMANTICO, nodo, f"Función '{nodo.nombre}' no declarada")
            return ERROR
        if simbolo.clase != FUNCION:
            self._error(SEMANTICO, nodo,
                        f"'{nodo.nombre}' es una variable, no una función, y no se puede llamar")
            return ERROR

        nodo.simbolo = simbolo
        esperados = len(simbolo.parametros)
        if recibidos != esperados:
            self._error(SEMANTICO, nodo,
                        f"La función '{nodo.nombre}' espera {esperados} argumento(s), "
                        f"pero recibió {recibidos}")
            return simbolo.tipo

        for i, (nombre_param, tipo_param) in enumerate(simbolo.parametros):
            nodo.argumentos[i] = self._ajustar(
                nodo.argumentos[i], tipo_param,
                lambda encontrado, n=i + 1, p=nombre_param, t=tipo_param:
                    f"Argumento {n} de '{nodo.nombre}' (parámetro '{p}'): se esperaba "
                    f"{_t(t)} y se encontró {encontrado}")
        return simbolo.tipo
