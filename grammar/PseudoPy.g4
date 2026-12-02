/*
 * PseudoPy.g4 — Gramática del lenguaje PseudoPy (pseudocódigo en español).
 *
 * Herramienta: ANTLR 4.13.2 (destino Python 3).
 * A partir de este archivo ANTLR genera, en la carpeta generated/:
 *   PseudoPyLexer.py    analizador léxico
 *   PseudoPyParser.py   analizador sintáctico
 *   PseudoPyVisitor.py  clase base para recorrer el árbol
 *
 * Regenerar:
 *   antlr4 -v 4.13.2 -encoding UTF-8 -Dlanguage=Python3 -visitor -no-listener -o generated -Xexact-output-dir grammar/PseudoPy.g4
 */
grammar PseudoPy;

// =====================================================================
//  REGLAS SINTÁCTICAS
// =====================================================================

programa
    : declaracion* EOF
    ;

declaracion
    : declFuncion
    | sentencia
    ;

// funcion nombre(a: entero, b: texto): entero { ... }
// Si se omite el tipo de retorno, la función no devuelve valor.
declFuncion
    : FUNCION IDENT PAR_IZQ parametros? PAR_DER (DOS_PUNTOS tipo)? bloque
    ;

parametros
    : parametro (COMA parametro)*
    ;

parametro
    : IDENT DOS_PUNTOS tipo
    ;

tipo
    : ENTERO
    | DECIMAL
    | TEXTO
    | BOOLEANO
    ;

bloque
    : LLAVE_IZQ sentencia* LLAVE_DER
    ;

sentencia
    : declVariable
    | asignacion
    | sentSi
    | sentMientras
    | sentPara
    | sentRetornar
    | sentEscribir
    | sentLlamada
    ;

// var total: entero = 0;
declVariable
    : VAR IDENT DOS_PUNTOS tipo (ASIGNA expr)? PUNTO_COMA
    ;

// total = total + 1;
asignacion
    : IDENT ASIGNA expr PUNTO_COMA
    ;

// si cond { ... } sino si cond { ... } sino { ... }
sentSi
    : SI expr bloque (SINO (sentSi | bloque))?
    ;

// mientras cond { ... }
sentMientras
    : MIENTRAS expr bloque
    ;

// para i desde 1 hasta 10 { ... }
sentPara
    : PARA IDENT DESDE expr HASTA expr bloque
    ;

// retornar;   retornar expr;
sentRetornar
    : RETORNAR expr? PUNTO_COMA
    ;

// escribir("Total:", total);
sentEscribir
    : ESCRIBIR PAR_IZQ argumentos? PAR_DER PUNTO_COMA
    ;

// saludar("Ana");
sentLlamada
    : IDENT PAR_IZQ argumentos? PAR_DER PUNTO_COMA
    ;

// ---------------------------------------------------------------------
//  Expresiones: de menor a mayor precedencia
// ---------------------------------------------------------------------

expr
    : disyuncion
    ;

disyuncion
    : conjuncion (O conjuncion)*
    ;

conjuncion
    : comparacion (Y comparacion)*
    ;

comparacion
    : suma ((MAYOR | MENOR | MAYOR_IGUAL | MENOR_IGUAL | IGUAL | DISTINTO) suma)*
    ;

suma
    : producto ((MAS | MENOS) producto)*
    ;

producto
    : unario ((POR | ENTRE | MODULO) unario)*
    ;

unario
    : (NO | MENOS) unario
    | llamada
    ;

llamada
    : IDENT PAR_IZQ argumentos? PAR_DER
    | primario
    ;

primario
    : ENTERO_LIT
    | DECIMAL_LIT
    | CADENA
    | VERDADERO
    | FALSO
    | IDENT
    | PAR_IZQ expr PAR_DER
    ;

argumentos
    : expr (COMA expr)*
    ;

// =====================================================================
//  REGLAS LÉXICAS
// =====================================================================

// --- Palabras reservadas ---
FUNCION   : 'funcion' ;
VAR       : 'var' ;
SI        : 'si' ;
SINO      : 'sino' ;
MIENTRAS  : 'mientras' ;
PARA      : 'para' ;
DESDE     : 'desde' ;
HASTA     : 'hasta' ;
RETORNAR  : 'retornar' ;
ESCRIBIR  : 'escribir' ;

// --- Tipos de dato ---
ENTERO    : 'entero' ;
DECIMAL   : 'decimal' ;
TEXTO     : 'texto' ;
BOOLEANO  : 'booleano' ;

// --- Literales lógicos y operadores lógicos ---
VERDADERO : 'verdadero' ;
FALSO     : 'falso' ;
Y         : 'y' ;
O         : 'o' ;
NO        : 'no' ;

// --- Operadores ---
IGUAL       : '==' ;
DISTINTO    : '!=' ;
MAYOR_IGUAL : '>=' ;
MENOR_IGUAL : '<=' ;
MAYOR       : '>' ;
MENOR       : '<' ;
ASIGNA      : '=' ;
MAS         : '+' ;
MENOS       : '-' ;
POR         : '*' ;
ENTRE       : '/' ;
MODULO      : '%' ;

// --- Delimitadores ---
PAR_IZQ    : '(' ;
PAR_DER    : ')' ;
LLAVE_IZQ  : '{' ;
LLAVE_DER  : '}' ;
COMA       : ',' ;
PUNTO_COMA : ';' ;
DOS_PUNTOS : ':' ;

// --- Literales ---
DECIMAL_LIT : [0-9]+ '.' [0-9]+ ;
ENTERO_LIT  : [0-9]+ ;
CADENA      : '"' ( ~["\\\r\n] | '\\' . )* '"' ;

// --- Identificadores (admiten acentos y ñ) ---
// Los códigos \u00XX corresponden a: á é í ó ú ü ñ Á É Í Ó Ú Ü Ñ
IDENT : LETRA (LETRA | [0-9])* ;

fragment LETRA
    : [a-zA-Z_]
    | [áéíóúüñ]
    | [ÁÉÍÓÚÜÑ]
    ;

// --- Se descartan ---
COMENTARIO_LINEA  : '//' ~[\r\n]* -> skip ;
COMENTARIO_BLOQUE : '/*' .*? '*/' -> skip ;
ESPACIOS          : [ \t\r\n]+ -> skip ;

// --- Tokens de error (los reporta la fase léxica) ---
CADENA_SIN_CERRAR  : '"' ( ~["\\\r\n] | '\\' . )* ;
CARACTER_INVALIDO  : . ;
