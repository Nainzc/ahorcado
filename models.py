class Jugador:
    def __init__(self, xnombre, xpuntaje=None):
        self.__nombre = xnombre
        if xpuntaje:
            self.__puntaje = xpuntaje
        else:
            self.__puntaje = 0

    def set_nombre(self, nombre):
        nombre_limpio = nombre.strip()
        if len(nombre_limpio) == 0:
            self.__nombre = "Jugador"
        else:
            self.__nombre = nombre_limpio

    def set_puntaje(self):
        xpuntaje = self.__puntaje + 1
        self.__puntaje = xpuntaje
        return self.__puntaje

    def get_nombre(self):
        return self.__nombre

    def get_puntaje(self):
        return self.__puntaje

class Palabra:
    def __init__(self, xpalabra: str, xdificultad=None, xcreada_por="Sistema"):
        self.__palabra = xpalabra.upper()
        self.creada_por = xcreada_por
        if xdificultad:
            self.dificultad = xdificultad
        else:
            self.dificultad = "Sin dificultad asignada"

    def set_dificultad(self, dificultad):
        self.dificultad = dificultad

    def get_palabra(self):
        return f"{self.__palabra}"

    def set_creado_por(self, creado_por):
        self.creado_por = creado_por


    