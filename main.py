from crear import palabras_usuario
from extras import menu_extras
from tabla import iniciar_Juego
from crear import jugadores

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
                iniciar_Juego(palabras_usuario, jugadores)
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