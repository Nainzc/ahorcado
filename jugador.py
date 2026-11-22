class Jugador:
    def __init__(self, xnombre, xsimbolo=None, xpuntaje=None):
        self.__nombre = xnombre
        self.__simbolo = xsimbolo
        if xpuntaje:
            self.__puntaje = xpuntaje
        else:
            self.__puntaje = 0

    def set_nombre(self, nombre):
        nombre_limpio = nombre.strip()
        if len(nombre_limpio) == 0:
            self.__nombre = Jugador
        else:
            self.__nombre = nombre_limpio

    def set_puntaje(self):
        xpuntaje = self.__puntaje + 1
        self.__puntaje = xpuntaje

    def set_simbolo(self, simbolo):
        simbolo_limpio = simbolo.strip().upper()
        if simbolo_limpio in ("X", "O"):
            self.__simbolo = simbolo_limpio
        else:
            raise ValueError("EL simbolo debe ser 'X' u 'O'.")

        return

class Palabra:
    def __init__(self, xpalabra: str, xdificultad=None):
        self.__palabra = xpalabra
        if xdificultad:
            self.dificultad = xdificultad
        else:
            self.dificultad = "Sin dificultad asignada"

    def set_dificultad(self, dificultad):
        self.dificultad = dificultad

    def get_palabra(self):
        return f"{self.__palabra}"


    