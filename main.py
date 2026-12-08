from crear import palabras_usuario
from extras import menu_extras
from tabla import iniciar_juego
from crear import jugadores

def menu():
    salir = False
    while True:
        print("===Juego Ahorcado===")
        print("1) Jugar") # Aquí seleccionan jugador y dificultad para empezar el juego
        print("2) Extras") # Aquí podran administrar palabras creadas por los jugadores y los jugadores
        print("3) Salir") # Salir del juego

        opc = int(input("> "))

        match opc:
            case 1:
                iniciar_juego(palabras_usuario, jugadores)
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