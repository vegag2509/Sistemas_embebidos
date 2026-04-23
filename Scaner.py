from Token_Types import Tokens
from Token import token
from typing import List, Dict, Any

class Scanner:
    def __init__(self, fuente: str):
        self.fuente = fuente
        self.tokens: List[token.token] = []
        self.inicio = 0
        self.actual = 0
        self.linea = 1
        self.columna = 1
        self.posicion = 0

        self.keywords: Dict[str, Tokens] = {
            'si': Tokens.SI,
            'sino': Tokens.NOT,
            'entonces' : Tokens.ENTONCES,
            'mientras': Tokens.MIENTRAS,
            'hacer': Tokens.HACER,
            'fin': Tokens.FIN,
            'verdadero': Tokens.BOOL,
            'falso': Tokens.BOOL,
            'y': Tokens.AND,
            'o': Tokens.OR,
            'no': Tokens.NOT,
            'switch' : Tokens.SWITCH,
            'turtle_' : Tokens.TURTLE
        }

        self.turtle_instructions = {
            'avanzar', 'retroceder', 'derecha', 'izquierda',
            'posicionar', 'poner_x', 'poner_y', 'circulo', 'velocidad',
            'bajar_lapiz', 'levantar_lapiz', 'grosor_lapiz', 'color_lapiz',
            'rellenar_color', 'comenzar_relleno', 'terminar_relleno',
            'reiniciar', 'limpiar', 'escribir', 'mostrar_tortuga',
            'ocultar_tortuga', 'forma', 'posicion', 'coord_x' , 'coord_y',
            'direccion', 'distancia', 'grados', 'radianes', 'esta_bajado',
            'color', 'es_visible', 'girar', 'grosor'
        }

        self.colors = {
            'rojo', 'azul', 'verde', 'amarillo', 'negro', 'blanco',
            'naranja', 'morado', 'rosa', 'gris', 'marron', 'cyan'
        }

        self.directions = {
            'norte', 'sur', 'este', 'oeste'
        }

    def scan_tokens(self) -> List[token]:
        """Escanea todo el codigo fuente y devuelve una lista de tokens"""
        while not self.is_at_end():
            self.inicio = self.actual
            self.scan_token()
        return self.tokens

    def scan_token(self):  
        "Procesa el siguiente token"
        c = self.advance()
        if c.isalpha() or c == '_':
            self.identificador()
        elif c.isdigit():
            self.number()
        elif c == '"':
            self.string()
        #espacios en blanco
        elif c in ' \t\r':
            pass #ignora espacios en blanco
        #Nueva linea
        elif c == '\n':
            self.add_token(Tokens.NUEVA_LINEA)
            self.linea += 1
            self.columna = 0
        #comentarios
        elif c == "#":
            while c != '\n' and not self.is_at_end():
                c = self.advance()
        #caracteres de un solo token
        elif c == "(":
            self.add_token(Tokens.AP_PARENTESIS)
        elif c == ")":
            self.add_token(Tokens.CI_PARENTESIS)
        elif c == "{":
            self.add_token(Tokens.AP_LLAVE)
        elif c == "}":
            self.add_token(Tokens.CI_LLAVE)
        elif c == "[":
            self.add_token(Tokens.AP_CORCHETE)
        elif c == "]":
            self.add_token(Tokens.CI_CORCHETE)
        elif c == ",":
            self.add_token(Tokens.COMA)
        elif c == ";":
            self.add_token(Tokens.PUNTO_COMA)
        elif c == ":":
            self.add_token(Tokens.DOSPUNTOS)
        elif c == ".":
            self.add_token(Tokens.PUNTO)
        elif c == "&":
            self.add_token(Tokens.AND)
        elif c == "|":
            self.add_token(Tokens.OR)
        elif c == "%":
            self.add_token(Tokens.MODULO)
        
        #Operadores de uno o dos caracteres
        elif c == "=":
            self.add_token(Tokens.ASIGNACION if self.match('=') else Tokens.IGUAL_QUE)
        elif c == "!":
            self.add_token(Tokens.NOT if self.match('=') else Tokens.DIFERENTE)
        elif c == "<":
            self.add_token(Tokens.MENOR if self.match('=') else Tokens.MENOR_IGUAL)
        elif c == ">":
            self.add_token(Tokens.MAYOR if self.match('=') else Tokens.MAYOR_IGUAL)
        elif c =="+":
            self.add_token(Tokens.SUMA)
        elif c == "-":
            self.add_token(Tokens.RESTA)
        elif c == "*":
            self.add_token(Tokens.MULTIPLICACION if self.match('*') else Tokens.POTENCIA)
        elif c == "/":
            self.add_token(Tokens.DIVICION if self.match('/') else Tokens.RAIZ)
        else:
            #caracter no reconocido
            raise Exception(f"Caracter inesperado {c} en linea {self.linea}, columna {self.columna}")
        
    def is_at_end(self) -> bool:
        """verifica is se ha llegado al final del código fuente"""
        return self.actual >= len(self.fuente)
    
    def add_token(self, token_type:Tokens, value:Any=None):
        """Añade un nuevo token a la lista"""
        if value is None:
            value = self.fuente[self.inicio:self.actual]

        #calcular la columna exacta de inicio del lexema
        columna = self.columna - (self.actual - self.inicio)

        self.tokens.append(token(
            type=token_type,
            value=value,
            linea=self.linea,
            columna=columna,
            posicion=self.inicio
        ))

    def advance(self) -> str:
        """Devuelve el siguiente caracter y avanza la posición """
        if self.is_at_end():
            return '\0'  
        c = self.fuente[self.actual]
        self.actual += 1
        self.columna += 1
        return c
        
    def string(self):
        """Procesa una cadena de texto entre comillas"""
        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == '\n':
                self.linea += 1
                self.columna = 0
            self.advance()
        
        if self.is_at_end():
            raise Exception("cadena de texto sin terminar")
        self.advance()
        #extraer el valor sin las comillas
        value = self.fuente[self.inicio + 1 : self.actual - 1]
        self.add_token(Tokens.CADENA, value)
    
    def number(self):
        """Procesa un numero (entero o decimal)"""
        while self.peek().isdigit():
            self.advance()
        if self.peek() == '.' and self.peek_next().isdigit():
            self.advance()
            while self.peek().isdigit():
                self.advance()
        text = self.fuente[self.inicio: self.actual]
        value = float(text) if '.' in text else int(text)
        self.add_token(Tokens.NUMERO, value)
    
    #WRAPPERS
    def identificador(self):
        """Procesa un identificador o palabra clave"""
        while self.peek().isalnum() or self.peek() == '_':
            self.advance()
        text = self.fuente[self.inicio: self.actual]
        #verifica si es una palabra clave
        if text in self.keywords:
            self.add_token(self.keywords[text], text)
        #verifica si en uns instruccion de turtle
        elif text in self.turtle_instructions:
            self.add_token(Tokens.TURTLE, text)
        #verifica si es un color
        elif text in self.colors:
            self.add_token(Tokens.COLOR, text)
        #verificar si es una direccion
        elif text in self.directions:
            self.add_token(Tokens.DIRECCION, text)
        ##es un identificador regular
        else:
            self.add_token(Tokens.ID, text)
        
    def match(self, expecter: str) -> bool:
        """verifica si el siguiente carácter coincide con el esperado"""
        if self.is_at_end():
            return False
        if self.fuente[self.actual] != expecter:
            return False
        self.actual += 1
        self.columna += 1
        self.posicion += 1
        return True
    
    def peek (self) -> str:
        """Mira el siguiente caracter sin consumirlo"""
        if self.is_at_end():
            return '\0'
        return self.fuente[self.actual]
    
    def peek_next(self) -> str:
        """Mira el caracter despues del siguiente sin consumiurlo"""
        if self.actual + 1 >= len(self.fuente):
            return '\0'
        return self.fuente[self.actual + 1]