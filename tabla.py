import random

def mostrarJugadoresCreados(jugadores):
   print("\n---jugadores registrados---")
   if not jugadores:
      print("No hay jugadores registrados aun.")
      return
   for indice, jugador in enumerate(jugadores, start=1):
      print(f"{indice}. {jugador.get_nombre()}")
   

def mostrarPalabrasCreadas(palabras_usuario):
   print("\n--- Palabras creadas por el usuario ---")
   if not palabras_usuario:
      print("No hay palabras registradas todavía.")
      return
   for indice, palabra in enumerate(palabras_usuario, start=1):
      print(f"{indice}. {palabra.get_palabra()}")


def iniciar_Juego(palabras_usuario, jugadores):
   mostrarPalabrasCreadas(palabras_usuario)
   mostrarJugadoresCreados(jugadores)


   if not palabras_usuario:
      print("Agrega al menos una palabra antes de iniciar el juego.")
      return

   palabraSecreta = random.choice(palabras_usuario).get_palabra().strip().lower()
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

      if "_" not in tablero:
         print(f"\n¡Felicidades! Adivinaste la palabra: {palabraSecreta}")
         break

      if errores == maxErrores:
         print(f"Has alcanzado el límite de fallos. La palabra era: {palabraSecreta}")
         break

      intento = input("Ingresa una letra: ").strip().lower()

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