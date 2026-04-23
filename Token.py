from dataclasses import dataclass
from typing import Any
from Token_Types import Tokens

@dataclass
class token:
    type: Tokens
    value: Any
    linea: int
    columna: int
    posicion: int

    def __str__(self):
        return f"Token(type={self.type}, value={self.value}, linea={self.linea}, columna={self.columna}, posicion={self.posicion})"
    def __repr__(self):
        return self.__str__()
    def __eq__(self, other):
        return self.type == other.type

    #Aritmeticos
    def is_SUMA(self) -> bool:
        return self.is_Type(Tokens.SUMA)

    def is_RESTA(self) -> bool:
        return self.is_Type(Tokens.RESTA)

    def is_MULTIPLICACION(self) -> bool:
        return self.is_Type(Tokens.MULTIPLICACION)

    def is_DIVICION(self) -> bool:
        return self.is_Type(Tokens.DIVICION)

    def is_POTENCIA(self) -> bool:
        return self.is_Type(Tokens.POTENCIA)

    def is_RAIZ(self) -> bool:
        return self.is_Type(Tokens.RAIZ)

    def is_MODULO(self) -> bool:
        return self.is_Type(Tokens.MODULO)

    #Relacionales
    def is_MAYOR(self) -> bool:
        return self.is_Type(Tokens.MAYOR)

    def is_MENOR(self) -> bool:
        return self.is_Type(Tokens.MENOR)

    def is_MAYOR_IGUAL(self) -> bool:
        return self.is_Type(Tokens.MAYOR_IGUAL)

    def is_MENOR_IGUAL(self) -> bool:
        return self.is_Type(Tokens.MENOR_IGUAL)

    def is_IGUAL_QUE(self) -> bool:
        return self.is_Type(Tokens.IGUAL_QUE)
    
    def is_DIFERENTE(self) -> bool:
        return self.is_Type(Tokens.DIFERENTE)

    #logicos
    def is_AND(self) -> bool:
        return self.is_Type(Tokens.AND)

    def is_OR(self) -> bool:
        return self.is_Type(Tokens.OR)

    def is_NOT(self) -> bool:
        return self.is_Type(Tokens.NOT)
    
    #Asignacion
    def is_ASIGNACION(self) -> bool:
        return self.is_Type(Tokens.ASIGNACION)

    #Delimitadores
    def is_PUNTO_COMA(self) -> bool:
        return self.is_Type(Tokens.PUNTO_COMA)

    def is_AP_PARENTESIS(self) -> bool:
        return self.is_Type(Tokens.AP_PARENTESIS)

    def is_CI_PARENTESIS(self) -> bool:
        return self.is_Type(Tokens.CI_PARENTESIS)

    def is_AP_CORCHETE(self) -> bool:
        return self.is_Type(Tokens.AP_CORCHETE)

    def is_CI_CORCHETE(self) -> bool:
        return self.is_Type(Tokens.CI_CORCHETE)

    def is_AP_LLAVE(self) -> bool:
        return self.is_Type(Tokens.AP_LLAVE)

    def is_CI_LLAVE(self) -> bool:
        return self.is_Type(Tokens.CI_LLAVE)
    
    def is_COMA(self) -> bool:
        return self.is_Type(Tokens.COMA)
    
    def is_COMENTARIO(self) -> bool:
        return self.is_Type(Tokens.COMENTARIO)
    
    def is_DOSPUNTOS(self) -> bool:
        return self.is_Type(Tokens.DOSPUNTOS)
    
    def is_PUNTO(self) -> bool:
        return self.is_Type(Tokens.PUNTO)
    
    def is_NUEVA_LINEA(self) -> bool:
        return self.is_Type(Tokens.NUEVA_LINEA)

    #Tipo Dato
    def is_CADENA(self) -> bool:
        return self.is_Type(Tokens.CADENA)

    def is_NUMERO(self) -> bool:
        return self.is_Type(Tokens.NUMERO)

    def is_BOOL(self) -> bool:
        return self.is_Type(Tokens.BOOL)

    #Palabras Reservadas
    def is_SI(self) -> bool:
        return self.is_Type(Tokens.SI)

    def is_ENTONCES(self) -> bool:
        return self.is_Type(Tokens.ENTONCES)

    def is_SINO(self) -> bool:
        return self.is_Type(Tokens.SINO)

    def is_MIENTRAS(self) -> bool:
        return self.is_Type(Tokens.MIENTRAS)

    def is_HACER(self) -> bool:
        return self.is_Type(Tokens.HACER)

    def is_SWITCH(self) -> bool:
        return self.is_Type(Tokens.SWITCH)
    
    def is_TURTLE(self) -> bool:
        return self.is_Type(Tokens.TURTLE_)

    def is_FIN(self) -> bool:
        return self.is_Type(Tokens.FIN)
    

    def is_Operator(self) -> bool:
        return self.type in[
            Tokens.SUMA,
            Tokens.RESTA,
            Tokens.MULTIPLICACION,
            Tokens.DIVICION,
            Tokens.POTENCIA,
            Tokens.RAIZ,
            Tokens.MODULO,
            Tokens.MAYOR,
            Tokens.MENOR,
            Tokens.MAYOR_IGUAL,
            Tokens.MENOR_IGUAL,
            Tokens.IGUAL_QUE,
            Tokens.AND,
            Tokens.OR,
            Tokens.NOT
        ]
    
    def is_opAritmetico(self) -> bool:
        return self.type in[
            Tokens.SUMA,
            Tokens.RESTA,
            Tokens.MULTIPLICACION,
            Tokens.DIVICION,
            Tokens.POTENCIA,
            Tokens.RAIZ,
            Tokens.MODULO
        ]
    
    def is_opLogico(self) -> bool:
        return self.type in[
            Tokens.AND,
            Tokens.OR,
            Tokens.NOT
        ]
    
    def is_opRelacional(self) -> bool:
        return self.type in[
            Tokens.MAYOR,
            Tokens.MENOR,
            Tokens.MAYOR_IGUAL,
            Tokens.MENOR_IGUAL,
            Tokens.IGUAL_QUE,
            Tokens.ASIGNACION,
            Tokens.DIFERENTE
        ]
    
    def is_delimitador(self) -> bool:
        return self.type in[
            Tokens.PUNTO_COMA,
            Tokens.AP_PARENTESIS,
            Tokens.CI_PARENTESIS,
            Tokens.AP_CORCHETE,
            Tokens.CI_CORCHETE,
            Tokens.AP_LLAVE,
            Tokens.CI_LLAVE,
            Tokens.COMA,
            Tokens.COMENTARIO,
            Tokens.DOSPUNTOS,
            Tokens.PUNTO,
            Tokens.NUEVA_LINEA
        ]
    
    def is_tipoDato(self) ->bool :
        return self.type in[
            Tokens.CADENA,
            Tokens.NUMERO,
            Tokens.BOOL,
            Tokens.ID
        ]

    def is_paReservada(self) -> bool:
        return self.type in[
            Tokens.SI,
            Tokens.ENTONCES,
            Tokens.SINO,
            Tokens.MIENTRAS,
            Tokens.HACER,
            Tokens.FIN,
            Tokens.SWITCH,
            Tokens.TURTLE
        ]
    
    def has_value(self, expected_value: Any) -> bool:
        return self.value == expected_value
    
    def matches(self, TokenType: Tokens, value: Any = None) -> bool:
        if value is None:
            return self.is_type(TokenType) 
        return self.has_value(value) and self.is_type(TokenType)
    