from crear import crear_jugador, crear_palabra, palabras_usuario, jugadores

def lista_palabras():
    if palabras_usuario:
        salir = False
        while True:
            print("==PALABRAS CREADAS===")
            for palabra in palabras_usuario:
                print(palabra.get_palabra(), "| Dficultad: ", palabra.dificultad)

            print("1) Eliminar palabra")
            print("2) Ordenar palabras alfabeticamente")
            print("3) Volver")
            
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
                    # Ordenar palabras de usuarios alfabeticamente
                    try:
                        ordenar_palabras_usuario_alfabeticamente(palabras_usuario)
                    except:
                        print("Esta opción no está dispoinible por el momento...")

                case 3:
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
            print("2) Ordenar por puntaje")
            print("3) Volver")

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
                    # Ordenar jugadores por puntaje
                    try:
                        ordenar_jugadores_porpuntaje(jugadores)
                    except:
                        print("Esta opción no está disponible por el momento...")

                case 3:
                    salir = True

                case _:
                    print("Esta opción no existe.")

            if salir:
                break
    else:
        print("No hay jugadores creados.")

def ordenar_jugadores_porpuntaje(jugadores):
    # Aquí ocuparemos el algoritmo de ordenamiento por selección directa
    # para ordenar la lista de jugadores por puntaje de mayor a menor
    n = len(jugadores)
    for i in range(n - 1):
        indice_mayor = i
        for j in range(i + 1, n):
            if jugadores[j].get_puntaje() > jugadores[indice_mayor].get_puntaje():
                indice_mayor = j
        jugadores[i], jugadores[indice_mayor] = jugadores[indice_mayor], jugadores[i]

    print("Jugadores han sido ordenados por puntaje de mayor a menor")

def ordenar_palabras_usuario_alfabeticamente(palabras_usuario):
    # Aquí ocuparemos el algoritmo de ordenamiento por insercción directa
    # para ordenar la lista de palabras creadas por los usuarios alfabéticamente
    n = len(palabras_usuario)
    for i in range(1, n):
        palabra_actual = palabras_usuario[i]
        j = i - 1
        while j >= 0 and palabras_usuario[j].get_palabra() > palabra_actual.get_palabra():
            palabras_usuario[j + 1] = palabras_usuario[j]
            j -= 1
        palabras_usuario[j + 1] = palabra_actual

    print("Palabras por usuario han sido ordenadas alfabéticamente")