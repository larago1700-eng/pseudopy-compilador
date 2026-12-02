# Generated from grammar/PseudoPy.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,47,246,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,1,0,5,0,54,
        8,0,10,0,12,0,57,9,0,1,0,1,0,1,1,1,1,3,1,63,8,1,1,2,1,2,1,2,1,2,
        3,2,69,8,2,1,2,1,2,1,2,3,2,74,8,2,1,2,1,2,1,3,1,3,1,3,5,3,81,8,3,
        10,3,12,3,84,9,3,1,4,1,4,1,4,1,4,1,5,1,5,1,6,1,6,5,6,94,8,6,10,6,
        12,6,97,9,6,1,6,1,6,1,7,1,7,1,7,1,7,1,7,1,7,1,7,1,7,3,7,109,8,7,
        1,8,1,8,1,8,1,8,1,8,1,8,3,8,117,8,8,1,8,1,8,1,9,1,9,1,9,1,9,1,9,
        1,10,1,10,1,10,1,10,1,10,1,10,3,10,132,8,10,3,10,134,8,10,1,11,1,
        11,1,11,1,11,1,12,1,12,1,12,1,12,1,12,1,12,1,12,1,12,1,13,1,13,3,
        13,150,8,13,1,13,1,13,1,14,1,14,1,14,3,14,157,8,14,1,14,1,14,1,14,
        1,15,1,15,1,15,3,15,165,8,15,1,15,1,15,1,15,1,16,1,16,1,17,1,17,
        1,17,5,17,175,8,17,10,17,12,17,178,9,17,1,18,1,18,1,18,5,18,183,
        8,18,10,18,12,18,186,9,18,1,19,1,19,1,19,5,19,191,8,19,10,19,12,
        19,194,9,19,1,20,1,20,1,20,5,20,199,8,20,10,20,12,20,202,9,20,1,
        21,1,21,1,21,5,21,207,8,21,10,21,12,21,210,9,21,1,22,1,22,1,22,3,
        22,215,8,22,1,23,1,23,1,23,3,23,220,8,23,1,23,1,23,3,23,224,8,23,
        1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,1,24,3,24,236,8,24,
        1,25,1,25,1,25,5,25,241,8,25,10,25,12,25,244,9,25,1,25,0,0,26,0,
        2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,
        48,50,0,5,1,0,11,14,1,0,20,25,1,0,27,28,1,0,29,31,2,0,19,19,28,28,
        253,0,55,1,0,0,0,2,62,1,0,0,0,4,64,1,0,0,0,6,77,1,0,0,0,8,85,1,0,
        0,0,10,89,1,0,0,0,12,91,1,0,0,0,14,108,1,0,0,0,16,110,1,0,0,0,18,
        120,1,0,0,0,20,125,1,0,0,0,22,135,1,0,0,0,24,139,1,0,0,0,26,147,
        1,0,0,0,28,153,1,0,0,0,30,161,1,0,0,0,32,169,1,0,0,0,34,171,1,0,
        0,0,36,179,1,0,0,0,38,187,1,0,0,0,40,195,1,0,0,0,42,203,1,0,0,0,
        44,214,1,0,0,0,46,223,1,0,0,0,48,235,1,0,0,0,50,237,1,0,0,0,52,54,
        3,2,1,0,53,52,1,0,0,0,54,57,1,0,0,0,55,53,1,0,0,0,55,56,1,0,0,0,
        56,58,1,0,0,0,57,55,1,0,0,0,58,59,5,0,0,1,59,1,1,0,0,0,60,63,3,4,
        2,0,61,63,3,14,7,0,62,60,1,0,0,0,62,61,1,0,0,0,63,3,1,0,0,0,64,65,
        5,1,0,0,65,66,5,42,0,0,66,68,5,32,0,0,67,69,3,6,3,0,68,67,1,0,0,
        0,68,69,1,0,0,0,69,70,1,0,0,0,70,73,5,33,0,0,71,72,5,38,0,0,72,74,
        3,10,5,0,73,71,1,0,0,0,73,74,1,0,0,0,74,75,1,0,0,0,75,76,3,12,6,
        0,76,5,1,0,0,0,77,82,3,8,4,0,78,79,5,36,0,0,79,81,3,8,4,0,80,78,
        1,0,0,0,81,84,1,0,0,0,82,80,1,0,0,0,82,83,1,0,0,0,83,7,1,0,0,0,84,
        82,1,0,0,0,85,86,5,42,0,0,86,87,5,38,0,0,87,88,3,10,5,0,88,9,1,0,
        0,0,89,90,7,0,0,0,90,11,1,0,0,0,91,95,5,34,0,0,92,94,3,14,7,0,93,
        92,1,0,0,0,94,97,1,0,0,0,95,93,1,0,0,0,95,96,1,0,0,0,96,98,1,0,0,
        0,97,95,1,0,0,0,98,99,5,35,0,0,99,13,1,0,0,0,100,109,3,16,8,0,101,
        109,3,18,9,0,102,109,3,20,10,0,103,109,3,22,11,0,104,109,3,24,12,
        0,105,109,3,26,13,0,106,109,3,28,14,0,107,109,3,30,15,0,108,100,
        1,0,0,0,108,101,1,0,0,0,108,102,1,0,0,0,108,103,1,0,0,0,108,104,
        1,0,0,0,108,105,1,0,0,0,108,106,1,0,0,0,108,107,1,0,0,0,109,15,1,
        0,0,0,110,111,5,2,0,0,111,112,5,42,0,0,112,113,5,38,0,0,113,116,
        3,10,5,0,114,115,5,26,0,0,115,117,3,32,16,0,116,114,1,0,0,0,116,
        117,1,0,0,0,117,118,1,0,0,0,118,119,5,37,0,0,119,17,1,0,0,0,120,
        121,5,42,0,0,121,122,5,26,0,0,122,123,3,32,16,0,123,124,5,37,0,0,
        124,19,1,0,0,0,125,126,5,3,0,0,126,127,3,32,16,0,127,133,3,12,6,
        0,128,131,5,4,0,0,129,132,3,20,10,0,130,132,3,12,6,0,131,129,1,0,
        0,0,131,130,1,0,0,0,132,134,1,0,0,0,133,128,1,0,0,0,133,134,1,0,
        0,0,134,21,1,0,0,0,135,136,5,5,0,0,136,137,3,32,16,0,137,138,3,12,
        6,0,138,23,1,0,0,0,139,140,5,6,0,0,140,141,5,42,0,0,141,142,5,7,
        0,0,142,143,3,32,16,0,143,144,5,8,0,0,144,145,3,32,16,0,145,146,
        3,12,6,0,146,25,1,0,0,0,147,149,5,9,0,0,148,150,3,32,16,0,149,148,
        1,0,0,0,149,150,1,0,0,0,150,151,1,0,0,0,151,152,5,37,0,0,152,27,
        1,0,0,0,153,154,5,10,0,0,154,156,5,32,0,0,155,157,3,50,25,0,156,
        155,1,0,0,0,156,157,1,0,0,0,157,158,1,0,0,0,158,159,5,33,0,0,159,
        160,5,37,0,0,160,29,1,0,0,0,161,162,5,42,0,0,162,164,5,32,0,0,163,
        165,3,50,25,0,164,163,1,0,0,0,164,165,1,0,0,0,165,166,1,0,0,0,166,
        167,5,33,0,0,167,168,5,37,0,0,168,31,1,0,0,0,169,170,3,34,17,0,170,
        33,1,0,0,0,171,176,3,36,18,0,172,173,5,18,0,0,173,175,3,36,18,0,
        174,172,1,0,0,0,175,178,1,0,0,0,176,174,1,0,0,0,176,177,1,0,0,0,
        177,35,1,0,0,0,178,176,1,0,0,0,179,184,3,38,19,0,180,181,5,17,0,
        0,181,183,3,38,19,0,182,180,1,0,0,0,183,186,1,0,0,0,184,182,1,0,
        0,0,184,185,1,0,0,0,185,37,1,0,0,0,186,184,1,0,0,0,187,192,3,40,
        20,0,188,189,7,1,0,0,189,191,3,40,20,0,190,188,1,0,0,0,191,194,1,
        0,0,0,192,190,1,0,0,0,192,193,1,0,0,0,193,39,1,0,0,0,194,192,1,0,
        0,0,195,200,3,42,21,0,196,197,7,2,0,0,197,199,3,42,21,0,198,196,
        1,0,0,0,199,202,1,0,0,0,200,198,1,0,0,0,200,201,1,0,0,0,201,41,1,
        0,0,0,202,200,1,0,0,0,203,208,3,44,22,0,204,205,7,3,0,0,205,207,
        3,44,22,0,206,204,1,0,0,0,207,210,1,0,0,0,208,206,1,0,0,0,208,209,
        1,0,0,0,209,43,1,0,0,0,210,208,1,0,0,0,211,212,7,4,0,0,212,215,3,
        44,22,0,213,215,3,46,23,0,214,211,1,0,0,0,214,213,1,0,0,0,215,45,
        1,0,0,0,216,217,5,42,0,0,217,219,5,32,0,0,218,220,3,50,25,0,219,
        218,1,0,0,0,219,220,1,0,0,0,220,221,1,0,0,0,221,224,5,33,0,0,222,
        224,3,48,24,0,223,216,1,0,0,0,223,222,1,0,0,0,224,47,1,0,0,0,225,
        236,5,40,0,0,226,236,5,39,0,0,227,236,5,41,0,0,228,236,5,15,0,0,
        229,236,5,16,0,0,230,236,5,42,0,0,231,232,5,32,0,0,232,233,3,32,
        16,0,233,234,5,33,0,0,234,236,1,0,0,0,235,225,1,0,0,0,235,226,1,
        0,0,0,235,227,1,0,0,0,235,228,1,0,0,0,235,229,1,0,0,0,235,230,1,
        0,0,0,235,231,1,0,0,0,236,49,1,0,0,0,237,242,3,32,16,0,238,239,5,
        36,0,0,239,241,3,32,16,0,240,238,1,0,0,0,241,244,1,0,0,0,242,240,
        1,0,0,0,242,243,1,0,0,0,243,51,1,0,0,0,244,242,1,0,0,0,23,55,62,
        68,73,82,95,108,116,131,133,149,156,164,176,184,192,200,208,214,
        219,223,235,242
    ]

class PseudoPyParser ( Parser ):

    grammarFileName = "PseudoPy.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'funcion'", "'var'", "'si'", "'sino'", 
                     "'mientras'", "'para'", "'desde'", "'hasta'", "'retornar'", 
                     "'escribir'", "'entero'", "'decimal'", "'texto'", "'booleano'", 
                     "'verdadero'", "'falso'", "'y'", "'o'", "'no'", "'=='", 
                     "'!='", "'>='", "'<='", "'>'", "'<'", "'='", "'+'", 
                     "'-'", "'*'", "'/'", "'%'", "'('", "')'", "'{'", "'}'", 
                     "','", "';'", "':'" ]

    symbolicNames = [ "<INVALID>", "FUNCION", "VAR", "SI", "SINO", "MIENTRAS", 
                      "PARA", "DESDE", "HASTA", "RETORNAR", "ESCRIBIR", 
                      "ENTERO", "DECIMAL", "TEXTO", "BOOLEANO", "VERDADERO", 
                      "FALSO", "Y", "O", "NO", "IGUAL", "DISTINTO", "MAYOR_IGUAL", 
                      "MENOR_IGUAL", "MAYOR", "MENOR", "ASIGNA", "MAS", 
                      "MENOS", "POR", "ENTRE", "MODULO", "PAR_IZQ", "PAR_DER", 
                      "LLAVE_IZQ", "LLAVE_DER", "COMA", "PUNTO_COMA", "DOS_PUNTOS", 
                      "DECIMAL_LIT", "ENTERO_LIT", "CADENA", "IDENT", "COMENTARIO_LINEA", 
                      "COMENTARIO_BLOQUE", "ESPACIOS", "CADENA_SIN_CERRAR", 
                      "CARACTER_INVALIDO" ]

    RULE_programa = 0
    RULE_declaracion = 1
    RULE_declFuncion = 2
    RULE_parametros = 3
    RULE_parametro = 4
    RULE_tipo = 5
    RULE_bloque = 6
    RULE_sentencia = 7
    RULE_declVariable = 8
    RULE_asignacion = 9
    RULE_sentSi = 10
    RULE_sentMientras = 11
    RULE_sentPara = 12
    RULE_sentRetornar = 13
    RULE_sentEscribir = 14
    RULE_sentLlamada = 15
    RULE_expr = 16
    RULE_disyuncion = 17
    RULE_conjuncion = 18
    RULE_comparacion = 19
    RULE_suma = 20
    RULE_producto = 21
    RULE_unario = 22
    RULE_llamada = 23
    RULE_primario = 24
    RULE_argumentos = 25

    ruleNames =  [ "programa", "declaracion", "declFuncion", "parametros", 
                   "parametro", "tipo", "bloque", "sentencia", "declVariable", 
                   "asignacion", "sentSi", "sentMientras", "sentPara", "sentRetornar", 
                   "sentEscribir", "sentLlamada", "expr", "disyuncion", 
                   "conjuncion", "comparacion", "suma", "producto", "unario", 
                   "llamada", "primario", "argumentos" ]

    EOF = Token.EOF
    FUNCION=1
    VAR=2
    SI=3
    SINO=4
    MIENTRAS=5
    PARA=6
    DESDE=7
    HASTA=8
    RETORNAR=9
    ESCRIBIR=10
    ENTERO=11
    DECIMAL=12
    TEXTO=13
    BOOLEANO=14
    VERDADERO=15
    FALSO=16
    Y=17
    O=18
    NO=19
    IGUAL=20
    DISTINTO=21
    MAYOR_IGUAL=22
    MENOR_IGUAL=23
    MAYOR=24
    MENOR=25
    ASIGNA=26
    MAS=27
    MENOS=28
    POR=29
    ENTRE=30
    MODULO=31
    PAR_IZQ=32
    PAR_DER=33
    LLAVE_IZQ=34
    LLAVE_DER=35
    COMA=36
    PUNTO_COMA=37
    DOS_PUNTOS=38
    DECIMAL_LIT=39
    ENTERO_LIT=40
    CADENA=41
    IDENT=42
    COMENTARIO_LINEA=43
    COMENTARIO_BLOQUE=44
    ESPACIOS=45
    CADENA_SIN_CERRAR=46
    CARACTER_INVALIDO=47

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(PseudoPyParser.EOF, 0)

        def declaracion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.DeclaracionContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.DeclaracionContext,i)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_programa

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrograma" ):
                return visitor.visitPrograma(self)
            else:
                return visitor.visitChildren(self)




    def programa(self):

        localctx = PseudoPyParser.ProgramaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_programa)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 55
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 4398046512750) != 0):
                self.state = 52
                self.declaracion()
                self.state = 57
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 58
            self.match(PseudoPyParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclaracionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def declFuncion(self):
            return self.getTypedRuleContext(PseudoPyParser.DeclFuncionContext,0)


        def sentencia(self):
            return self.getTypedRuleContext(PseudoPyParser.SentenciaContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_declaracion

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclaracion" ):
                return visitor.visitDeclaracion(self)
            else:
                return visitor.visitChildren(self)




    def declaracion(self):

        localctx = PseudoPyParser.DeclaracionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_declaracion)
        try:
            self.state = 62
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 60
                self.declFuncion()
                pass
            elif token in [2, 3, 5, 6, 9, 10, 42]:
                self.enterOuterAlt(localctx, 2)
                self.state = 61
                self.sentencia()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclFuncionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FUNCION(self):
            return self.getToken(PseudoPyParser.FUNCION, 0)

        def IDENT(self):
            return self.getToken(PseudoPyParser.IDENT, 0)

        def PAR_IZQ(self):
            return self.getToken(PseudoPyParser.PAR_IZQ, 0)

        def PAR_DER(self):
            return self.getToken(PseudoPyParser.PAR_DER, 0)

        def bloque(self):
            return self.getTypedRuleContext(PseudoPyParser.BloqueContext,0)


        def parametros(self):
            return self.getTypedRuleContext(PseudoPyParser.ParametrosContext,0)


        def DOS_PUNTOS(self):
            return self.getToken(PseudoPyParser.DOS_PUNTOS, 0)

        def tipo(self):
            return self.getTypedRuleContext(PseudoPyParser.TipoContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_declFuncion

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclFuncion" ):
                return visitor.visitDeclFuncion(self)
            else:
                return visitor.visitChildren(self)




    def declFuncion(self):

        localctx = PseudoPyParser.DeclFuncionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_declFuncion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 64
            self.match(PseudoPyParser.FUNCION)
            self.state = 65
            self.match(PseudoPyParser.IDENT)
            self.state = 66
            self.match(PseudoPyParser.PAR_IZQ)
            self.state = 68
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==42:
                self.state = 67
                self.parametros()


            self.state = 70
            self.match(PseudoPyParser.PAR_DER)
            self.state = 73
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==38:
                self.state = 71
                self.match(PseudoPyParser.DOS_PUNTOS)
                self.state = 72
                self.tipo()


            self.state = 75
            self.bloque()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParametrosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def parametro(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.ParametroContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.ParametroContext,i)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.COMA)
            else:
                return self.getToken(PseudoPyParser.COMA, i)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_parametros

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParametros" ):
                return visitor.visitParametros(self)
            else:
                return visitor.visitChildren(self)




    def parametros(self):

        localctx = PseudoPyParser.ParametrosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_parametros)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 77
            self.parametro()
            self.state = 82
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==36:
                self.state = 78
                self.match(PseudoPyParser.COMA)
                self.state = 79
                self.parametro()
                self.state = 84
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParametroContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(PseudoPyParser.IDENT, 0)

        def DOS_PUNTOS(self):
            return self.getToken(PseudoPyParser.DOS_PUNTOS, 0)

        def tipo(self):
            return self.getTypedRuleContext(PseudoPyParser.TipoContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_parametro

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParametro" ):
                return visitor.visitParametro(self)
            else:
                return visitor.visitChildren(self)




    def parametro(self):

        localctx = PseudoPyParser.ParametroContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_parametro)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 85
            self.match(PseudoPyParser.IDENT)
            self.state = 86
            self.match(PseudoPyParser.DOS_PUNTOS)
            self.state = 87
            self.tipo()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TipoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ENTERO(self):
            return self.getToken(PseudoPyParser.ENTERO, 0)

        def DECIMAL(self):
            return self.getToken(PseudoPyParser.DECIMAL, 0)

        def TEXTO(self):
            return self.getToken(PseudoPyParser.TEXTO, 0)

        def BOOLEANO(self):
            return self.getToken(PseudoPyParser.BOOLEANO, 0)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_tipo

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTipo" ):
                return visitor.visitTipo(self)
            else:
                return visitor.visitChildren(self)




    def tipo(self):

        localctx = PseudoPyParser.TipoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_tipo)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 89
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 30720) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BloqueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LLAVE_IZQ(self):
            return self.getToken(PseudoPyParser.LLAVE_IZQ, 0)

        def LLAVE_DER(self):
            return self.getToken(PseudoPyParser.LLAVE_DER, 0)

        def sentencia(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.SentenciaContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.SentenciaContext,i)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_bloque

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBloque" ):
                return visitor.visitBloque(self)
            else:
                return visitor.visitChildren(self)




    def bloque(self):

        localctx = PseudoPyParser.BloqueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_bloque)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 91
            self.match(PseudoPyParser.LLAVE_IZQ)
            self.state = 95
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 4398046512748) != 0):
                self.state = 92
                self.sentencia()
                self.state = 97
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 98
            self.match(PseudoPyParser.LLAVE_DER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentenciaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def declVariable(self):
            return self.getTypedRuleContext(PseudoPyParser.DeclVariableContext,0)


        def asignacion(self):
            return self.getTypedRuleContext(PseudoPyParser.AsignacionContext,0)


        def sentSi(self):
            return self.getTypedRuleContext(PseudoPyParser.SentSiContext,0)


        def sentMientras(self):
            return self.getTypedRuleContext(PseudoPyParser.SentMientrasContext,0)


        def sentPara(self):
            return self.getTypedRuleContext(PseudoPyParser.SentParaContext,0)


        def sentRetornar(self):
            return self.getTypedRuleContext(PseudoPyParser.SentRetornarContext,0)


        def sentEscribir(self):
            return self.getTypedRuleContext(PseudoPyParser.SentEscribirContext,0)


        def sentLlamada(self):
            return self.getTypedRuleContext(PseudoPyParser.SentLlamadaContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_sentencia

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentencia" ):
                return visitor.visitSentencia(self)
            else:
                return visitor.visitChildren(self)




    def sentencia(self):

        localctx = PseudoPyParser.SentenciaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_sentencia)
        try:
            self.state = 108
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 100
                self.declVariable()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 101
                self.asignacion()
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 102
                self.sentSi()
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 103
                self.sentMientras()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 104
                self.sentPara()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 105
                self.sentRetornar()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 106
                self.sentEscribir()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 107
                self.sentLlamada()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeclVariableContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def VAR(self):
            return self.getToken(PseudoPyParser.VAR, 0)

        def IDENT(self):
            return self.getToken(PseudoPyParser.IDENT, 0)

        def DOS_PUNTOS(self):
            return self.getToken(PseudoPyParser.DOS_PUNTOS, 0)

        def tipo(self):
            return self.getTypedRuleContext(PseudoPyParser.TipoContext,0)


        def PUNTO_COMA(self):
            return self.getToken(PseudoPyParser.PUNTO_COMA, 0)

        def ASIGNA(self):
            return self.getToken(PseudoPyParser.ASIGNA, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoPyParser.ExprContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_declVariable

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeclVariable" ):
                return visitor.visitDeclVariable(self)
            else:
                return visitor.visitChildren(self)




    def declVariable(self):

        localctx = PseudoPyParser.DeclVariableContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_declVariable)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 110
            self.match(PseudoPyParser.VAR)
            self.state = 111
            self.match(PseudoPyParser.IDENT)
            self.state = 112
            self.match(PseudoPyParser.DOS_PUNTOS)
            self.state = 113
            self.tipo()
            self.state = 116
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==26:
                self.state = 114
                self.match(PseudoPyParser.ASIGNA)
                self.state = 115
                self.expr()


            self.state = 118
            self.match(PseudoPyParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AsignacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(PseudoPyParser.IDENT, 0)

        def ASIGNA(self):
            return self.getToken(PseudoPyParser.ASIGNA, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoPyParser.ExprContext,0)


        def PUNTO_COMA(self):
            return self.getToken(PseudoPyParser.PUNTO_COMA, 0)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_asignacion

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAsignacion" ):
                return visitor.visitAsignacion(self)
            else:
                return visitor.visitChildren(self)




    def asignacion(self):

        localctx = PseudoPyParser.AsignacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_asignacion)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 120
            self.match(PseudoPyParser.IDENT)
            self.state = 121
            self.match(PseudoPyParser.ASIGNA)
            self.state = 122
            self.expr()
            self.state = 123
            self.match(PseudoPyParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentSiContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SI(self):
            return self.getToken(PseudoPyParser.SI, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoPyParser.ExprContext,0)


        def bloque(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.BloqueContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.BloqueContext,i)


        def SINO(self):
            return self.getToken(PseudoPyParser.SINO, 0)

        def sentSi(self):
            return self.getTypedRuleContext(PseudoPyParser.SentSiContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_sentSi

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentSi" ):
                return visitor.visitSentSi(self)
            else:
                return visitor.visitChildren(self)




    def sentSi(self):

        localctx = PseudoPyParser.SentSiContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_sentSi)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 125
            self.match(PseudoPyParser.SI)
            self.state = 126
            self.expr()
            self.state = 127
            self.bloque()
            self.state = 133
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==4:
                self.state = 128
                self.match(PseudoPyParser.SINO)
                self.state = 131
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [3]:
                    self.state = 129
                    self.sentSi()
                    pass
                elif token in [34]:
                    self.state = 130
                    self.bloque()
                    pass
                else:
                    raise NoViableAltException(self)



        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentMientrasContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MIENTRAS(self):
            return self.getToken(PseudoPyParser.MIENTRAS, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoPyParser.ExprContext,0)


        def bloque(self):
            return self.getTypedRuleContext(PseudoPyParser.BloqueContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_sentMientras

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentMientras" ):
                return visitor.visitSentMientras(self)
            else:
                return visitor.visitChildren(self)




    def sentMientras(self):

        localctx = PseudoPyParser.SentMientrasContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_sentMientras)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 135
            self.match(PseudoPyParser.MIENTRAS)
            self.state = 136
            self.expr()
            self.state = 137
            self.bloque()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentParaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PARA(self):
            return self.getToken(PseudoPyParser.PARA, 0)

        def IDENT(self):
            return self.getToken(PseudoPyParser.IDENT, 0)

        def DESDE(self):
            return self.getToken(PseudoPyParser.DESDE, 0)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.ExprContext,i)


        def HASTA(self):
            return self.getToken(PseudoPyParser.HASTA, 0)

        def bloque(self):
            return self.getTypedRuleContext(PseudoPyParser.BloqueContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_sentPara

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentPara" ):
                return visitor.visitSentPara(self)
            else:
                return visitor.visitChildren(self)




    def sentPara(self):

        localctx = PseudoPyParser.SentParaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_sentPara)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 139
            self.match(PseudoPyParser.PARA)
            self.state = 140
            self.match(PseudoPyParser.IDENT)
            self.state = 141
            self.match(PseudoPyParser.DESDE)
            self.state = 142
            self.expr()
            self.state = 143
            self.match(PseudoPyParser.HASTA)
            self.state = 144
            self.expr()
            self.state = 145
            self.bloque()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentRetornarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETORNAR(self):
            return self.getToken(PseudoPyParser.RETORNAR, 0)

        def PUNTO_COMA(self):
            return self.getToken(PseudoPyParser.PUNTO_COMA, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoPyParser.ExprContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_sentRetornar

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentRetornar" ):
                return visitor.visitSentRetornar(self)
            else:
                return visitor.visitChildren(self)




    def sentRetornar(self):

        localctx = PseudoPyParser.SentRetornarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_sentRetornar)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 147
            self.match(PseudoPyParser.RETORNAR)
            self.state = 149
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 8250901233664) != 0):
                self.state = 148
                self.expr()


            self.state = 151
            self.match(PseudoPyParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentEscribirContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ESCRIBIR(self):
            return self.getToken(PseudoPyParser.ESCRIBIR, 0)

        def PAR_IZQ(self):
            return self.getToken(PseudoPyParser.PAR_IZQ, 0)

        def PAR_DER(self):
            return self.getToken(PseudoPyParser.PAR_DER, 0)

        def PUNTO_COMA(self):
            return self.getToken(PseudoPyParser.PUNTO_COMA, 0)

        def argumentos(self):
            return self.getTypedRuleContext(PseudoPyParser.ArgumentosContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_sentEscribir

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentEscribir" ):
                return visitor.visitSentEscribir(self)
            else:
                return visitor.visitChildren(self)




    def sentEscribir(self):

        localctx = PseudoPyParser.SentEscribirContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_sentEscribir)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 153
            self.match(PseudoPyParser.ESCRIBIR)
            self.state = 154
            self.match(PseudoPyParser.PAR_IZQ)
            self.state = 156
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 8250901233664) != 0):
                self.state = 155
                self.argumentos()


            self.state = 158
            self.match(PseudoPyParser.PAR_DER)
            self.state = 159
            self.match(PseudoPyParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SentLlamadaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(PseudoPyParser.IDENT, 0)

        def PAR_IZQ(self):
            return self.getToken(PseudoPyParser.PAR_IZQ, 0)

        def PAR_DER(self):
            return self.getToken(PseudoPyParser.PAR_DER, 0)

        def PUNTO_COMA(self):
            return self.getToken(PseudoPyParser.PUNTO_COMA, 0)

        def argumentos(self):
            return self.getTypedRuleContext(PseudoPyParser.ArgumentosContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_sentLlamada

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSentLlamada" ):
                return visitor.visitSentLlamada(self)
            else:
                return visitor.visitChildren(self)




    def sentLlamada(self):

        localctx = PseudoPyParser.SentLlamadaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_sentLlamada)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 161
            self.match(PseudoPyParser.IDENT)
            self.state = 162
            self.match(PseudoPyParser.PAR_IZQ)
            self.state = 164
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 8250901233664) != 0):
                self.state = 163
                self.argumentos()


            self.state = 166
            self.match(PseudoPyParser.PAR_DER)
            self.state = 167
            self.match(PseudoPyParser.PUNTO_COMA)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def disyuncion(self):
            return self.getTypedRuleContext(PseudoPyParser.DisyuncionContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_expr

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)




    def expr(self):

        localctx = PseudoPyParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_expr)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 169
            self.disyuncion()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DisyuncionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def conjuncion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.ConjuncionContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.ConjuncionContext,i)


        def O(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.O)
            else:
                return self.getToken(PseudoPyParser.O, i)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_disyuncion

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDisyuncion" ):
                return visitor.visitDisyuncion(self)
            else:
                return visitor.visitChildren(self)




    def disyuncion(self):

        localctx = PseudoPyParser.DisyuncionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_disyuncion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 171
            self.conjuncion()
            self.state = 176
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==18:
                self.state = 172
                self.match(PseudoPyParser.O)
                self.state = 173
                self.conjuncion()
                self.state = 178
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConjuncionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def comparacion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.ComparacionContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.ComparacionContext,i)


        def Y(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.Y)
            else:
                return self.getToken(PseudoPyParser.Y, i)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_conjuncion

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConjuncion" ):
                return visitor.visitConjuncion(self)
            else:
                return visitor.visitChildren(self)




    def conjuncion(self):

        localctx = PseudoPyParser.ConjuncionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_conjuncion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 179
            self.comparacion()
            self.state = 184
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==17:
                self.state = 180
                self.match(PseudoPyParser.Y)
                self.state = 181
                self.comparacion()
                self.state = 186
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ComparacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def suma(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.SumaContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.SumaContext,i)


        def MAYOR(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.MAYOR)
            else:
                return self.getToken(PseudoPyParser.MAYOR, i)

        def MENOR(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.MENOR)
            else:
                return self.getToken(PseudoPyParser.MENOR, i)

        def MAYOR_IGUAL(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.MAYOR_IGUAL)
            else:
                return self.getToken(PseudoPyParser.MAYOR_IGUAL, i)

        def MENOR_IGUAL(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.MENOR_IGUAL)
            else:
                return self.getToken(PseudoPyParser.MENOR_IGUAL, i)

        def IGUAL(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.IGUAL)
            else:
                return self.getToken(PseudoPyParser.IGUAL, i)

        def DISTINTO(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.DISTINTO)
            else:
                return self.getToken(PseudoPyParser.DISTINTO, i)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_comparacion

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparacion" ):
                return visitor.visitComparacion(self)
            else:
                return visitor.visitChildren(self)




    def comparacion(self):

        localctx = PseudoPyParser.ComparacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_comparacion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 187
            self.suma()
            self.state = 192
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 66060288) != 0):
                self.state = 188
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 66060288) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 189
                self.suma()
                self.state = 194
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SumaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def producto(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.ProductoContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.ProductoContext,i)


        def MAS(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.MAS)
            else:
                return self.getToken(PseudoPyParser.MAS, i)

        def MENOS(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.MENOS)
            else:
                return self.getToken(PseudoPyParser.MENOS, i)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_suma

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSuma" ):
                return visitor.visitSuma(self)
            else:
                return visitor.visitChildren(self)




    def suma(self):

        localctx = PseudoPyParser.SumaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_suma)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 195
            self.producto()
            self.state = 200
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==27 or _la==28:
                self.state = 196
                _la = self._input.LA(1)
                if not(_la==27 or _la==28):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 197
                self.producto()
                self.state = 202
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProductoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unario(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.UnarioContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.UnarioContext,i)


        def POR(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.POR)
            else:
                return self.getToken(PseudoPyParser.POR, i)

        def ENTRE(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.ENTRE)
            else:
                return self.getToken(PseudoPyParser.ENTRE, i)

        def MODULO(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.MODULO)
            else:
                return self.getToken(PseudoPyParser.MODULO, i)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_producto

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProducto" ):
                return visitor.visitProducto(self)
            else:
                return visitor.visitChildren(self)




    def producto(self):

        localctx = PseudoPyParser.ProductoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_producto)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 203
            self.unario()
            self.state = 208
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 3758096384) != 0):
                self.state = 204
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 3758096384) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 205
                self.unario()
                self.state = 210
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UnarioContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unario(self):
            return self.getTypedRuleContext(PseudoPyParser.UnarioContext,0)


        def NO(self):
            return self.getToken(PseudoPyParser.NO, 0)

        def MENOS(self):
            return self.getToken(PseudoPyParser.MENOS, 0)

        def llamada(self):
            return self.getTypedRuleContext(PseudoPyParser.LlamadaContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_unario

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnario" ):
                return visitor.visitUnario(self)
            else:
                return visitor.visitChildren(self)




    def unario(self):

        localctx = PseudoPyParser.UnarioContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_unario)
        self._la = 0 # Token type
        try:
            self.state = 214
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [19, 28]:
                self.enterOuterAlt(localctx, 1)
                self.state = 211
                _la = self._input.LA(1)
                if not(_la==19 or _la==28):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 212
                self.unario()
                pass
            elif token in [15, 16, 32, 39, 40, 41, 42]:
                self.enterOuterAlt(localctx, 2)
                self.state = 213
                self.llamada()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LlamadaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENT(self):
            return self.getToken(PseudoPyParser.IDENT, 0)

        def PAR_IZQ(self):
            return self.getToken(PseudoPyParser.PAR_IZQ, 0)

        def PAR_DER(self):
            return self.getToken(PseudoPyParser.PAR_DER, 0)

        def argumentos(self):
            return self.getTypedRuleContext(PseudoPyParser.ArgumentosContext,0)


        def primario(self):
            return self.getTypedRuleContext(PseudoPyParser.PrimarioContext,0)


        def getRuleIndex(self):
            return PseudoPyParser.RULE_llamada

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLlamada" ):
                return visitor.visitLlamada(self)
            else:
                return visitor.visitChildren(self)




    def llamada(self):

        localctx = PseudoPyParser.LlamadaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_llamada)
        self._la = 0 # Token type
        try:
            self.state = 223
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,20,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 216
                self.match(PseudoPyParser.IDENT)
                self.state = 217
                self.match(PseudoPyParser.PAR_IZQ)
                self.state = 219
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 8250901233664) != 0):
                    self.state = 218
                    self.argumentos()


                self.state = 221
                self.match(PseudoPyParser.PAR_DER)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 222
                self.primario()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimarioContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ENTERO_LIT(self):
            return self.getToken(PseudoPyParser.ENTERO_LIT, 0)

        def DECIMAL_LIT(self):
            return self.getToken(PseudoPyParser.DECIMAL_LIT, 0)

        def CADENA(self):
            return self.getToken(PseudoPyParser.CADENA, 0)

        def VERDADERO(self):
            return self.getToken(PseudoPyParser.VERDADERO, 0)

        def FALSO(self):
            return self.getToken(PseudoPyParser.FALSO, 0)

        def IDENT(self):
            return self.getToken(PseudoPyParser.IDENT, 0)

        def PAR_IZQ(self):
            return self.getToken(PseudoPyParser.PAR_IZQ, 0)

        def expr(self):
            return self.getTypedRuleContext(PseudoPyParser.ExprContext,0)


        def PAR_DER(self):
            return self.getToken(PseudoPyParser.PAR_DER, 0)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_primario

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimario" ):
                return visitor.visitPrimario(self)
            else:
                return visitor.visitChildren(self)




    def primario(self):

        localctx = PseudoPyParser.PrimarioContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_primario)
        try:
            self.state = 235
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [40]:
                self.enterOuterAlt(localctx, 1)
                self.state = 225
                self.match(PseudoPyParser.ENTERO_LIT)
                pass
            elif token in [39]:
                self.enterOuterAlt(localctx, 2)
                self.state = 226
                self.match(PseudoPyParser.DECIMAL_LIT)
                pass
            elif token in [41]:
                self.enterOuterAlt(localctx, 3)
                self.state = 227
                self.match(PseudoPyParser.CADENA)
                pass
            elif token in [15]:
                self.enterOuterAlt(localctx, 4)
                self.state = 228
                self.match(PseudoPyParser.VERDADERO)
                pass
            elif token in [16]:
                self.enterOuterAlt(localctx, 5)
                self.state = 229
                self.match(PseudoPyParser.FALSO)
                pass
            elif token in [42]:
                self.enterOuterAlt(localctx, 6)
                self.state = 230
                self.match(PseudoPyParser.IDENT)
                pass
            elif token in [32]:
                self.enterOuterAlt(localctx, 7)
                self.state = 231
                self.match(PseudoPyParser.PAR_IZQ)
                self.state = 232
                self.expr()
                self.state = 233
                self.match(PseudoPyParser.PAR_DER)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgumentosContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PseudoPyParser.ExprContext)
            else:
                return self.getTypedRuleContext(PseudoPyParser.ExprContext,i)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(PseudoPyParser.COMA)
            else:
                return self.getToken(PseudoPyParser.COMA, i)

        def getRuleIndex(self):
            return PseudoPyParser.RULE_argumentos

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgumentos" ):
                return visitor.visitArgumentos(self)
            else:
                return visitor.visitChildren(self)




    def argumentos(self):

        localctx = PseudoPyParser.ArgumentosContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_argumentos)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 237
            self.expr()
            self.state = 242
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==36:
                self.state = 238
                self.match(PseudoPyParser.COMA)
                self.state = 239
                self.expr()
                self.state = 244
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





