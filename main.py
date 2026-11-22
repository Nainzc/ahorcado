from crear import crear_jugador, crear_palabra

def menu():
    print("===Juego Ahorcado===")
    salir = False
    while True:
        print("1) Jugar")
        print("2) Judadores")
        print("3) Extras")
        print("4) Salir")

        opc = int(input("> "))

        match opc:
            case 1:
                print("Jugar")
            case 2:
                crear_jugador()
            case 3:
                crear_palabra()
            case 4:
                salir = True
            case _:
                print("Esta opción no existe")

        if salir:
            break

if __name__ == "__main__":
    menu()