from crear import crear_jugador, crear_palabra, palabras_usuario, jugadores

def lista_palabras():
    if palabras_usuario:
        salir = False
        while True:
            print("==PALABRAS CREADAS===")
            for palabra in palabras_usuario:
                print(palabra.get_palabra(), "| Dficultad: ", palabra.dificultad)

            print("1) Eliminar palabra")
            print("2) Volver")
            
            opc = int(input("> "))

            match opc:
                case 1:
                    palabra_eliminar = input("Ingrese la palabra a eliminar: ")
                    encontrado = False

                    for palabra in palabras_usuario:
                        if palabra.get_palabra() == palabra_eliminar.upper():
                            palabras_usuario.remove(palabra)
                            print("Palabra ", palabra_eliminar, " eliminada correctamente.")
                            encontrado = True

                    if not encontrado:
                        print("La palabra no existe en la lista de palabras creadas.")
                    else:
                        salir = True

                case 2:
                    salir = True

                case _:
                    print("Esta opción no existe.")

            if salir:
                break

    else:
        print("No hay palabras creadas por los usuarios.")
        
def lista_jugadores():
    if jugadores:
        salir = False
        while True:
            print("===JUGADORES CREADOS===")
            for jugador in jugadores:
                print("Nombre: ", jugador.get_nombre(), "| Puntaje: ", jugador.get_puntaje())

            print("1) Eliminar jugador")
            print("2) Volver")

            opc = int(input("> "))

            match opc:
                case 1:
                    jugador_eliminar = input("Ingrese el nombre del jugador a eliminar: ")
                    encontrado = False

                    for jugador in jugadores:
                        if jugador.get_nombre() == jugador_eliminar:
                            jugadores.remove(jugador)
                            print("Jugador ", jugador_eliminar, " eliminado correctamente.")
                            encontrado = True
                            break

                    if not encontrado:
                        print("El jugador no existe en la lista de jugadores creados.")
                    else:
                        salir = True    

                case 2:
                    salir = True

                case _:
                    print("Esta opción no existe.")

            if salir:
                break
    else:
        print("No hay jugadores creados.")