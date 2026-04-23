from enum import Enum, auto

class Tokens(Enum):
    #Aritméticos
    SUMA = auto()
    RESTA = auto()
    MULTIPLICACION = auto()
    DIVICION = auto()
    POTENCIA = auto()
    RAIZ = auto()
    MODULO = auto()
    
    #relacionales
    MAYOR = auto()
    MENOR = auto()
    MAYOR_IGUAL = auto()
    MENOR_IGUAL = auto()
    IGUAL_QUE = auto()
    ASIGNACION = auto()
    DIFERENTE = auto()

    #Logicos
    AND = auto()
    OR = auto()
    NOT = auto()
    
    #Delimitadores
    PUNTO_COMA = auto()
    AP_PARENTESIS = auto()
    CI_PARENTESIS = auto()
    AP_CORCHETE = auto()
    CI_CORCHETE = auto()
    AP_LLAVE = auto()
    CI_LLAVE = auto()
    COMA = auto()
    COMENTARIO = auto()
    DOSPUNTOS = auto()
    PUNTO = auto()
    NUEVA_LINEA = auto()
    
    #Tipo Dato
    CADENA = auto()
    NUMERO = auto()
    BOOL = auto()
    ID = auto()

    #reservadas
    SI = auto()
    ENTONCES = auto()
    SINO = auto()
    MIENTRAS = auto()
    HACER = auto()
    FIN = auto()
    SWITCH = auto()
    TURTLE = auto()
