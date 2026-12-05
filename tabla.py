import random # Random nos permite escoger un número aleatorio en un rango establecido
from crear import palabras_usuario, palabras_sistema, jugadores

def mostrarJugadoresCreados(jugadores):
   # Aquí se muestra un menu al usuario para que elija el jugador a ocupar
   while True:
      print("\n---jugadores registrados---")
      if not jugadores:
         print("No hay jugadores registrados aun.")
         return "NO HAY JUGADORES"
      else:
         for indice, jugador in enumerate(jugadores, start=1):
            print(f"{indice}. {jugador.get_nombre()}")

         try:
            jugador_a_ocupar = int(input("Número de jugador a ocupar: "))
            if jugador_a_ocupar < 1 or jugador_a_ocupar > len(jugadores):
               print("Número de jugador incorrecto.")
               continue
            else:
               jugador_activo = jugadores[jugador_a_ocupar - 1]
               return jugador_activo
         except:
            print("Número de jugador incorrecto.")

def mostrarPalabrasCreadas(palabras_usuario):
   # Aquí se muestra un menu al usuario para que elija la dificultad a jugar,
   salir = False
   while True:
      print("\n--- Seleccione dificultad a jugar ---")

      print("1) Fácil. \n2) Normal \n3)Dificil \n4)Cancelar juego")
      try:
         opc = int(input("Número de dificultad a jugar: "))
      except:
         print("Número de dificultad incorrecto.")
         continue
      if opc == 1:
         return "FACIL"
      elif opc == 2:
         return "NORMAL"
      elif opc == 3:
         return "DIFICIL"
      elif opc == 4:
         salir = True
      else:
         print("Esa opción no es valida.")

      if salir:
         return "SALIR"

def iniciar_Juego(palabras_usuario, jugadores):
   jugador_actual = mostrarJugadoresCreados(jugadores)
   if jugador_actual != "NO HAY JUGADORES":
      dificultad = mostrarPalabrasCreadas(palabras_usuario)
   else:
      print("Agrega al menos un jugador antes de iniciar el juego.")
      return

   if dificultad == "SALIR":
      print("=== Regresando al menu... ===")
      return

   # Aquí unimos las palabras del sistema y usuario en una sola lista para que el juego pueda escoger
   # con Random una palabra de cualquiera de las dos listas
   palabrasJuntas = palabras_sistema + palabras_usuario
   palabrasFiltradas = [palabra for palabra in palabrasJuntas if palabra.dificultad == dificultad]

   # Si por alguna razón no hay palabras disponibles
   # se notifica y regresa al menú prinicipal
   if not palabrasFiltradas:
      print("No hay palabras disponibles para la dificultad seleccionada.")
      return

   # Ocupamos random para escoger una palabra de la lista filtrada de forma aleatoria
   palabraSecreta = random.choice(palabrasFiltradas).get_palabra().strip().upper()
   letrasAdivinadas = []
   errores = 0
   maxErrores = len(AHORCADO) - 1

   print("\n¡Comienza el juego del ahorcado!")

   while errores <= maxErrores:
      tablero = " ".join(
        [letra if letra in letrasAdivinadas else "_" for letra in palabraSecreta]
     )
      print(f"\nPalabra: {tablero}")
      print(f"Errores actuales: {errores} / {maxErrores}")
      print(AHORCADO[errores])
      print("Letras usadas: ", letrasAdivinadas)

      if "_" not in tablero:
         print(f"\n¡Felicidades! Adivinaste la palabra: {palabraSecreta}")
         puntaje = jugador_actual.set_puntaje()
         print("El jugador ", jugador_actual.get_nombre(), "ha sumado un punto. Puntaje actual: ", puntaje)
         input("Presiona Enter para continuar...")
         break

      if errores == maxErrores:
         print(f"Has alcanzado el límite de fallos. La palabra era: {palabraSecreta}")
         input("Presiona Enter para continuar...")
         break

      intento = input("Ingresa una letra: ").strip().upper()

      if len(intento) != 1 or not intento.isalpha():
         print("Ingresa solo una letra válida.")
         continue

      if intento in letrasAdivinadas:
         print("Ya intentaste esa letra.")
         continue

      letrasAdivinadas.append(intento)

      if intento in palabraSecreta:
         print("¡Buen tiro! La letra está en la palabra.")
      else:
         errores += 1
         print("Fallaste en este intento.")

AHORCADO = [
   """
   ------
   |    |
   |
   |
   |
   |
   =========
   """,
   """
   ------
   |    |
   |    O
   |
   |
   |
   =========
   """,
   """
   ------
   |    |
   |    O
   |    |
   |
   |
   =========
   """,
   """
   ------
   |    |
   |    O
   |   /|
   |
   |
   =========
   """,
   """
   ------
   |    |
   |    O
   |   /|\\
   |
   |
   =========
   """,
   """
   ------
   |    |
   |    O
   |   /|\\
   |   /
   |
   =========
   """,
   """
   ------
   |    |
   |    O
   |   /|\\
   |   / \\
   |
   =========
   """,
]