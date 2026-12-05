from crear import crear_jugador, crear_palabra
from records import lista_palabras, lista_jugadores

def menu_extras():
    salir = False
    while True:
        print("===EXTRAS===")
        print("1) Crear palabra")
        print("2) Crear jugador")
        print("3) Ver palabras creadas")
        print("4) Ver jugadores creados")
        print("5) Volver")

        try:
            opc = int(input("> "))
        except:
            print("Opción inválida.")
            continue

        match opc:
            case 1:
                crear_palabra()
            case 2:
                crear_jugador()
            case 3:
                lista_palabras()
            case 4:
                lista_jugadores()
            case 5:
                salir = True
            case _:
                print("Esta opción no existe")

        if salir:
            break