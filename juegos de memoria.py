import pygame
import random
pygame.init()

pantalla = pygame.display.set_mode((800, 650))
pygame.display.set_caption("Juego de Memoria")

blanco = (255, 255, 255)
azul = (40, 90, 180)
verde = (40, 160, 90)
rojo = (200, 50, 50)
fondo = (20, 25, 50)

fuente = pygame.font.SysFont("Arial", 25)
grande = pygame.font.SysFont("Arial", 40)

reloj = pygame.time.Clock()

# NIVELES
niveles = {
    1: [3, 4, 30],
    2: [4, 4, 20],
    3: [4, 5, 15]
}


# MOSTRAR TEXTO CENTRADO
def texto(mensaje, x, y, tipo, color):
    imagen = tipo.render(str(mensaje), True, color)
    rectangulo = imagen.get_rect(center=(x, y))
    pantalla.blit(imagen, rectangulo)


# INICIAR NIVEL
def iniciar_nivel(numero):
    global nivel, cartas, descubiertas
    global seleccionadas, tiempo_inicio
    global filas, columnas, tiempo_limite
    global jugador, puntos, esperando

    nivel = numero

    filas = niveles[nivel][0]
    columnas = niveles[nivel][1]
    tiempo_limite = niveles[nivel][2]

    simbolos = [
        "1", "A", "+", "2", "B",
        "-", "3", "C", "*", "4",
        "D", "/", "5", "E", "%",
        "6", "F", "#", "7", "G"
    ]

    cantidad = filas * columnas // 2

    cartas = simbolos[:cantidad] * 2
    random.shuffle(cartas)

    descubiertas = [False] * len(cartas)
    seleccionadas = []

    jugador = 0
    esperando = False

    if numero == 1:
        puntos = [0, 0]

    tiempo_inicio = pygame.time.get_ticks()


# MENU PRINCIPAL
estado = "menu"
nivel = 1
puntos = [0, 0]

while True:

    reloj.tick(60)
    pantalla.fill(fondo)

    # MENU
    if estado == "menu":

        texto("JUEGO DE MEMORIA", 400, 180, grande, blanco)

        boton_jugar = pygame.Rect(250, 280, 300, 70)
        boton_salir = pygame.Rect(250, 390, 300, 70)

        pygame.draw.rect(pantalla, azul, boton_jugar)
        pygame.draw.rect(pantalla, rojo, boton_salir)

        texto("JUGAR", 400, 315, fuente, blanco)
        texto("SALIR", 400, 425, fuente, blanco)

    # JUEGO
    elif estado == "juego":

        tiempo_actual = pygame.time.get_ticks()
        segundos = (tiempo_actual - tiempo_inicio) // 1000
        tiempo_restante = tiempo_limite - segundos

        if tiempo_restante <= 0:
            tiempo_restante = 0
            resultado = "tiempo"
            estado = "final"

        if estado == "juego":

            # COMPROBAR PAREJAS
            if len(seleccionadas) == 2 and not esperando:

                primera = seleccionadas[0]
                segunda = seleccionadas[1]

                if cartas[primera] == cartas[segunda]:

                    descubiertas[primera] = True
                    descubiertas[segunda] = True

                    puntos[jugador] += 1
                    seleccionadas = []

                    if all(descubiertas):

                        if nivel < 3:
                            estado = "siguiente"
                        else:
                            resultado = "ganado"
                            estado = "final"

                else:
                    esperando = True
                    tiempo_espera = pygame.time.get_ticks()

            # CAMBIAR TURNO
            if esperando:

                if tiempo_actual - tiempo_espera >= 700:
                    seleccionadas = []
                    esperando = False
                    jugador = 1 - jugador

            # INFORMACION DEL JUEGO
            texto("NIVEL " + str(nivel), 400, 35, grande, blanco)

            texto("Tiempo: " + str(tiempo_restante),
                  400, 95, fuente, blanco)

            texto("Jugador 1: " + str(puntos[0]),
                  180, 150, fuente, blanco)

            texto("Jugador 2: " + str(puntos[1]),
                  620, 150, fuente, blanco)

            texto("Turno del jugador " + str(jugador + 1),
                  400, 190, fuente, verde)

            # MOSTRAR CARTAS
            botones = []

            for i in range(len(cartas)):

                x = (800 - (columnas * 125 +
                     (columnas - 1) * 12)) // 2

                x = x + (i % columnas) * 137
                y = 225 + (i // columnas) * 87

                boton = pygame.Rect(x, y, 125, 75)
                botones.append(boton)

                if descubiertas[i] or i in seleccionadas:
                    color = verde
                else:
                    color = azul

                pygame.draw.rect(pantalla, color, boton)

                if descubiertas[i] or i in seleccionadas:
                    texto(cartas[i], x + 62, y + 37,
                          grande, blanco)

    # SIGUIENTE NIVEL
    elif estado == "siguiente":

        texto("¡NIVEL COMPLETADO!", 400, 150,
              grande, verde)

        texto("Puntos del jugador 1: " + str(puntos[0]),
              400, 230, fuente, blanco)

        texto("Puntos del jugador 2: " + str(puntos[1]),
              400, 280, fuente, blanco)

        boton_siguiente = pygame.Rect(250, 350, 300, 65)

        pygame.draw.rect(pantalla, azul, boton_siguiente)

        texto("SIGUIENTE NIVEL", 400, 382, fuente, blanco)

    # RESULTADO FINAL
    elif estado == "final":

        if resultado == "tiempo":
            texto("SE ACABO EL TIEMPO", 400, 100,
                  grande, rojo)
        else:
            texto("¡PARTIDA COMPLETADA!", 400, 100,
                  grande, verde)

        texto("Jugador 1: " + str(puntos[0]),
              400, 220, fuente, blanco)

        texto("Jugador 2: " + str(puntos[1]),
              400, 270, fuente, blanco)

        if puntos[0] > puntos[1]:
            texto("GANADOR: JUGADOR 1", 400, 350,
                  grande, verde)

        elif puntos[1] > puntos[0]:
            texto("GANADOR: JUGADOR 2", 400, 350,
                  grande, verde)

        else:
            texto("RESULTADO: EMPATE", 400, 350,
                  grande, blanco)

        boton_menu = pygame.Rect(250, 450, 300, 65)

        pygame.draw.rect(pantalla, rojo, boton_menu)

        texto("MENU PRINCIPAL", 400, 482, fuente, blanco)

    pygame.display.update()

    # EVENTOS
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:
                estado = "menu"

        if evento.type == pygame.MOUSEBUTTONDOWN:

            # MENU
            if estado == "menu":

                if boton_jugar.collidepoint(evento.pos):
                    iniciar_nivel(1)
                    estado = "juego"

                elif boton_salir.collidepoint(evento.pos):
                    pygame.quit()
                    raise SystemExit

            # SELECCIONAR CARTAS
            elif estado == "juego":

                if not esperando and len(seleccionadas) < 2:

                    for i in range(len(botones)):

                        if botones[i].collidepoint(evento.pos):

                            if not descubiertas[i] and i not in seleccionadas:
                                seleccionadas.append(i)

            # AVANZAR NIVEL
            elif estado == "siguiente":

                if boton_siguiente.collidepoint(evento.pos):
                    iniciar_nivel(nivel + 1)
                    estado = "juego"

            # REGRESAR AL MENU
            elif estado == "final":

                if boton_menu.collidepoint(evento.pos):
                    estado = "menu"
