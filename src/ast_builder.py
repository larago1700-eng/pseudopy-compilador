"""
ast_builder.py — Construcción del AST.

Recorre el árbol de derivación de ANTLR con el patrón Visitor y crea los
nodos definidos en ast_nodes.py. Cada método visitX corresponde a una regla
de grammar/PseudoPy.g4.
"""

from antlr4.tree.Tree import TerminalNode

import ast_nodes as ast
from utils import preparar_rutas

preparar_rutas()
from PseudoPyParser import PseudoPyParser  # noqa: E402  (generado por ANTLR)
from PseudoPyVisitor import PseudoPyVisitor  # noqa: E402  (generado por ANTLR)

_ESCAPES = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}


def _decodificar_cadena(texto: str) -> str:
    """Quita las comillas de una cadena y resuelve \\n, \\t, \\" y \\\\."""
    cuerpo = texto[1:-1]
    resultado = []
    i = 0
    while i < len(cuerpo):
        if cuerpo[i] == "\\" and i + 1 < len(cuerpo):
            resultado.append(_ESCAPES.get(cuerpo[i + 1], cuerpo[i + 1]))
            i += 2
        else:
            resultado.append(cuerpo[i])
            i += 1
    return "".join(resultado)


def _pos(token) -> dict:
    """Línea y columna (desde 1) de un token."""
    return {"linea": token.line, "columna": token.column + 1}


class ConstructorAST(PseudoPyVisitor):
    """Visitor que transforma el árbol de ANTLR en el AST del compilador."""

    # ------------------------------------------------------------------
    # Programa y declaraciones
    # ------------------------------------------------------------------
    def visitPrograma(self, ctx: PseudoPyParser.ProgramaContext):
        declaraciones = [self.visit(d) for d in ctx.declaracion()]
        return ast.Programa(declaraciones, linea=1, columna=1)

    def visitDeclaracion(self, ctx: PseudoPyParser.DeclaracionContext):
        return self.visit(ctx.declFuncion() or ctx.sentencia())

    def visitDeclFuncion(self, ctx: PseudoPyParser.DeclFuncionContext):
        parametros = []
        if ctx.parametros() is not None:
            for p in ctx.parametros().parametro():
                parametros.append(ast.Parametro(p.IDENT().getText(), p.tipo().getText(),
                                                **_pos(p.IDENT().symbol)))
        tipo_retorno = ctx.tipo().getText() if ctx.tipo() is not None else ast.VACIO
        return ast.DeclFuncion(ctx.IDENT().getText(), parametros, tipo_retorno,
                               self.visit(ctx.bloque()), **_pos(ctx.IDENT().symbol))

    def visitBloque(self, ctx: PseudoPyParser.BloqueContext):
        return ast.Bloque([self.visit(s) for s in ctx.sentencia()], **_pos(ctx.start))

    # ------------------------------------------------------------------
    # Sentencias
    # ------------------------------------------------------------------
    def visitSentencia(self, ctx: PseudoPyParser.SentenciaContext):
        return self.visit(ctx.getChild(0))

    def visitDeclVariable(self, ctx: PseudoPyParser.DeclVariableContext):
        inicial = self.visit(ctx.expr()) if ctx.expr() is not None else None
        return ast.DeclVariable(ctx.IDENT().getText(), ctx.tipo().getText(), inicial,
                                **_pos(ctx.IDENT().symbol))

    def visitAsignacion(self, ctx: PseudoPyParser.AsignacionContext):
        return ast.Asignacion(ctx.IDENT().getText(), self.visit(ctx.expr()),
                              **_pos(ctx.IDENT().symbol))

    def visitSentSi(self, ctx: PseudoPyParser.SentSiContext):
        sino = None
        if ctx.sentSi() is not None:            # sino si ...
            sino = self.visit(ctx.sentSi())
        elif len(ctx.bloque()) > 1:             # sino { ... }
            sino = self.visit(ctx.bloque(1))
        return ast.Si(self.visit(ctx.expr()), self.visit(ctx.bloque(0)), sino, **_pos(ctx.start))

    def visitSentMientras(self, ctx: PseudoPyParser.SentMientrasContext):
        return ast.Mientras(self.visit(ctx.expr()), self.visit(ctx.bloque()), **_pos(ctx.start))

    def visitSentPara(self, ctx: PseudoPyParser.SentParaContext):
        return ast.Para(ctx.IDENT().getText(), self.visit(ctx.expr(0)), self.visit(ctx.expr(1)),
                        self.visit(ctx.bloque()), **_pos(ctx.IDENT().symbol))

    def visitSentRetornar(self, ctx: PseudoPyParser.SentRetornarContext):
        valor = self.visit(ctx.expr()) if ctx.expr() is not None else None
        return ast.Retornar(valor, **_pos(ctx.start))

    def visitSentEscribir(self, ctx: PseudoPyParser.SentEscribirContext):
        return ast.Escribir(self._argumentos(ctx.argumentos()), **_pos(ctx.start))

    def visitSentLlamada(self, ctx: PseudoPyParser.SentLlamadaContext):
        llamada = ast.Llamada(ctx.IDENT().getText(), self._argumentos(ctx.argumentos()),
                              **_pos(ctx.IDENT().symbol))
        return ast.SentenciaLlamada(llamada, **_pos(ctx.start))

    # ------------------------------------------------------------------
    # Expresiones
    # ------------------------------------------------------------------
    def visitExpr(self, ctx: PseudoPyParser.ExprContext):
        return self.visit(ctx.disyuncion())

    def _cadena_binaria(self, ctx):
        """
        Reglas de la forma  operando (operador operando)*.
        Se asocian por la izquierda: a - b - c  =>  (a - b) - c.
        """
        resultado = self.visit(ctx.getChild(0))
        for i in range(1, ctx.getChildCount(), 2):
            operador = ctx.getChild(i)
            derecha = self.visit(ctx.getChild(i + 1))
            resultado = ast.Binaria(operador.getText(), resultado, derecha,
                                    **_pos(operador.symbol))
        return resultado

    def visitDisyuncion(self, ctx):
        return self._cadena_binaria(ctx)

    def visitConjuncion(self, ctx):
        return self._cadena_binaria(ctx)

    def visitComparacion(self, ctx):
        return self._cadena_binaria(ctx)

    def visitSuma(self, ctx):
        return self._cadena_binaria(ctx)

    def visitProducto(self, ctx):
        return self._cadena_binaria(ctx)

    def visitUnario(self, ctx: PseudoPyParser.UnarioContext):
        if ctx.llamada() is not None:
            return self.visit(ctx.llamada())
        operador = ctx.getChild(0)
        return ast.Unaria(operador.getText(), self.visit(ctx.unario()), **_pos(operador.symbol))

    def visitLlamada(self, ctx: PseudoPyParser.LlamadaContext):
        if ctx.primario() is not None:
            return self.visit(ctx.primario())
        return ast.Llamada(ctx.IDENT().getText(), self._argumentos(ctx.argumentos()),
                           **_pos(ctx.IDENT().symbol))

    def visitPrimario(self, ctx: PseudoPyParser.PrimarioContext):
        if ctx.expr() is not None:              # ( expr )
            return self.visit(ctx.expr())
        nodo: TerminalNode = ctx.getChild(0)
        token = nodo.symbol
        texto = token.text
        if token.type == PseudoPyParser.ENTERO_LIT:
            return ast.Literal(int(texto), **_pos(token))
        if token.type == PseudoPyParser.DECIMAL_LIT:
            return ast.Literal(float(texto), **_pos(token))
        if token.type == PseudoPyParser.CADENA:
            return ast.Literal(_decodificar_cadena(texto), **_pos(token))
        if token.type == PseudoPyParser.VERDADERO:
            return ast.Literal(True, **_pos(token))
        if token.type == PseudoPyParser.FALSO:
            return ast.Literal(False, **_pos(token))
        return ast.Identificador(texto, **_pos(token))

    def _argumentos(self, ctx) -> list:
        if ctx is None:
            return []
        return [self.visit(e) for e in ctx.expr()]


def construir_ast(arbol_antlr) -> ast.Programa:
    """Punto de entrada: árbol de ANTLR -> AST."""
    return ConstructorAST().visit(arbol_antlr)
