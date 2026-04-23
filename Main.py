from Scaner import Scanner

def main():
    pseudocode = '''
    avanzar 100
    girar 90
    si verdadero entonces
        rotulo "Hola mundo"
    fin
    '''
    scanner = Scanner(pseudocode)
    tokens = scanner.scan_tokens()

    for token in tokens:
        print(token)
    
    print ("\nAnalisis lexico completo sin errores....")

if __name__ == "__main__": 
    main()
