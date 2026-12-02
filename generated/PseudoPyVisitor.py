# Generated from grammar/PseudoPy.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PseudoPyParser import PseudoPyParser
else:
    from PseudoPyParser import PseudoPyParser

# This class defines a complete generic visitor for a parse tree produced by PseudoPyParser.

class PseudoPyVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by PseudoPyParser#programa.
    def visitPrograma(self, ctx:PseudoPyParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#declaracion.
    def visitDeclaracion(self, ctx:PseudoPyParser.DeclaracionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#declFuncion.
    def visitDeclFuncion(self, ctx:PseudoPyParser.DeclFuncionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#parametros.
    def visitParametros(self, ctx:PseudoPyParser.ParametrosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#parametro.
    def visitParametro(self, ctx:PseudoPyParser.ParametroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#tipo.
    def visitTipo(self, ctx:PseudoPyParser.TipoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#bloque.
    def visitBloque(self, ctx:PseudoPyParser.BloqueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#sentencia.
    def visitSentencia(self, ctx:PseudoPyParser.SentenciaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#declVariable.
    def visitDeclVariable(self, ctx:PseudoPyParser.DeclVariableContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#asignacion.
    def visitAsignacion(self, ctx:PseudoPyParser.AsignacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#sentSi.
    def visitSentSi(self, ctx:PseudoPyParser.SentSiContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#sentMientras.
    def visitSentMientras(self, ctx:PseudoPyParser.SentMientrasContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#sentPara.
    def visitSentPara(self, ctx:PseudoPyParser.SentParaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#sentRetornar.
    def visitSentRetornar(self, ctx:PseudoPyParser.SentRetornarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#sentEscribir.
    def visitSentEscribir(self, ctx:PseudoPyParser.SentEscribirContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#sentLlamada.
    def visitSentLlamada(self, ctx:PseudoPyParser.SentLlamadaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#expr.
    def visitExpr(self, ctx:PseudoPyParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#disyuncion.
    def visitDisyuncion(self, ctx:PseudoPyParser.DisyuncionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#conjuncion.
    def visitConjuncion(self, ctx:PseudoPyParser.ConjuncionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#comparacion.
    def visitComparacion(self, ctx:PseudoPyParser.ComparacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#suma.
    def visitSuma(self, ctx:PseudoPyParser.SumaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#producto.
    def visitProducto(self, ctx:PseudoPyParser.ProductoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#unario.
    def visitUnario(self, ctx:PseudoPyParser.UnarioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#llamada.
    def visitLlamada(self, ctx:PseudoPyParser.LlamadaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#primario.
    def visitPrimario(self, ctx:PseudoPyParser.PrimarioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PseudoPyParser#argumentos.
    def visitArgumentos(self, ctx:PseudoPyParser.ArgumentosContext):
        return self.visitChildren(ctx)



del PseudoPyParser