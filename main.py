from extras import menu_extras

def menu():
    print("===Juego Ahorcado===")
    salir = False
    while True:
        print("1) Jugar")
        print("2) Extras") # Aquí podran administrar palabras creadas por los jugadores y los jugadores
        print("3) Salir")

        opc = int(input("> "))

        match opc:
            case 1:
                print("Jugar")
            case 2:
                menu_extras()
            case 3:
                salir = True
            case _:
                print("Esta opción no existe")

        if salir:
            break

if __name__ == "__main__":
    menu()