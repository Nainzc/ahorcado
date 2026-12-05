from models import Jugador, Palabra

caracteres = ["!", "#", "$", ",", ";", ".", "-", "_", "(", ")", "/", "@", "?", "*"]

palabras_sistema = [Palabra("GATO", "FACIL"), Palabra("NOTA", "FACIL"), Palabra("COLLAR", "NORMAL"), Palabra("FIESTA", "NORMAL"), Palabra("RASCACIELOS", "DIFICIL"), Palabra("REPOSTERIA", "DIFICIL")]

palabras_usuario = []

jugadores = []

def crear_jugador():
    print("===CREAR JUGADOR===")
    nombre = input("Nombre del jugador: ")
    creado = Jugador(nombre)
    print("Jugador creado correctamente.")
    jugadores.append(creado)

def crear_palabra():
    palabra = input("Palabra: ")
    if validar_palabra(palabra):
        creado = Palabra(palabra)
        print("Palabra creada correctamnte")
        print("Calculando dificultad...")
        print("Dificultad asignada: ", asignar_dificultad(creado))
        creado.set_creado_por("Usuario")
        print(creado.get_palabra())
        palabras_usuario.append(creado)


def validar_palabra(palabra):
    valido = False
    p = len(palabra)

    if palabra.isdigit():
        print("La palabra es incorrecta")
    elif p <= 1:
        print("La palabra no puede ser una letra o vacío. No se creo la palabra.")
    else:
        valido = True
        for caracter in caracteres:
            for letra in palabra:
                if letra == caracter or letra.isdigit() or letra.isspace():
                    valido = False
                    break
            if not valido:
                break
                
        if not valido:
            print("La palabra contiene caracteres invalidos. No se guardo la palabra.")
    return valido

def asignar_dificultad(creado):
    palabra = creado.get_palabra()
    n = len(palabra)
    if n <=4:
        dificultad = "FACIL"
        creado.set_dificultad(dificultad)
    elif n <=7:
        dificultad= "NORMAL"
        creado.set_dificultad(dificultad)
    else:
        dificultad = "DIFICIL"
        creado.set_dificultad(dificultad)
        
    return dificultad