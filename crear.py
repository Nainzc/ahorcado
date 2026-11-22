from jugador import Jugador, Palabra

caracteres = ["!", "#", "$", ",", ";", ".", "-", "_", "(", ")", "/"]

def crear_jugador():
    print("===CREAR JUGADOR===")
    nombre = input("Nombre del jugador: ")
    creado = Jugador(nombre)
    simbolo = input("Simbolo a ocupar(O/X):")
    creado.set_simbolo(simbolo)
    print("Jugador creado correctamente.")
    return

def crear_palabra():
    palabra = input("Palabra: ")
    if validar_palabra(palabra):
        creado = Palabra(palabra)
        print("Palabra creada correctamnte")
        print("Calculando dificultad...")
        print("Dificultad asignada: ", asignar_dificultad(creado))
        print(creado.get_palabra())


def validar_palabra(palabra):
    if palabra.isdigit():
        print("La palabra es incorrecta")
    else:
        p = len(palabra)
        if p == 1:
            print("La palabra no puede ser una letra. No se creo la palabra.")
            valido = False
        else:
            valido = True
            for caracter in caracteres:
                for letra in palabra:
                    if letra != caracter:
                        continue
                    else:
                        print("La palabra contiene caracteres invalidos. No se guardo la palabra.")
                        valido = False
                        break
                if not valido:
                    break
                else:
                    continue
    return valido

def asignar_dificultad(creado):
    palabra = creado.get_palabra()
    n = len(palabra)
    if n <=4:
        dificultad = "Fácil"
        creado.set_dificultad(dificultad)
    elif n <=7:
        dificultad= "Normal"
        creado.set_dificultad(dificultad)
    else:
        dificultad = "Dificil"
        creado.set_dificultad(dificultad)
        
    return dificultad