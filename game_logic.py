
import random


# CREAR TABLERO
def crear_tablero(nivel):

    simbolos = [
        "1", "A", "+", "2", "B",
        "-", "3", "C", "*", "4",
        "D", "/", "5", "E", "%",
        "6", "F", "#", "7", "G"
    ]

    if nivel == 1:
        cantidad = 6

    elif nivel == 2:
        cantidad = 8

    else:
        cantidad = 10

    cartas = simbolos[:cantidad] * 2

    random.shuffle(cartas)

    return cartas


# VALIDAR CARTAS
def validar_cartas(posicion1, posicion2, tablero, descubiertas):

    if posicion1 < 0 or posicion1 >= len(tablero):
        return False

    if posicion2 < 0 or posicion2 >= len(tablero):
        return False

    if posicion1 == posicion2:
        return False

    if descubiertas[posicion1] or descubiertas[posicion2]:
        return False

    return True


# COMPROBAR PAREJA
def comprobar_pareja(posicion1, posicion2, tablero):

    if tablero[posicion1] == tablero[posicion2]:
        return True

    else:
        return False


# COMPROBAR FIN DE PARTIDA
def comprobar_fin_partida(descubiertas):

    for carta in descubiertas:

        if carta == False:
            return False

    return True


# DETERMINAR RESULTADO
def determinar_resultado(puntos):

    if puntos[0] > puntos[1]:
        return "Jugador 1"

    elif puntos[1] > puntos[0]:
        return "Jugador 2"

    else:
        return "Empate"
