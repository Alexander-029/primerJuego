import pygame
import random
import math
from pygame import mixer
# Inicializar a pygame
pygame.init()

#Crear pantalla del juego
pantalla = pygame.display.set_mode((800, 600))


#Titulo e Icono
pygame.display.set_caption("Invasion Espacial")
icono = pygame.image.load('img/ovni.png')
pygame.display.set_icon(icono)
fondo = pygame.image.load('img/Fondo.jpg')

#Agregar musica de fondo
mixer.music.load('sonido/MusicaFondo.mp3')
mixer.music.set_volume(0.3)
mixer.music.play(-1)

#Variables del jugador
img_jugador = pygame.image.load('img/cohete.png')
jugador_x = 368
jugador_y = 500
jugador_x_cambio = 0

#Variables del enemigo
img_enemigo = []
enemigo_x = []
enemigo_y = []
enemigo_x_cambio = []
enemigo_y_cambio = []
cantidad_enemigos = 8

for e in range(cantidad_enemigos):
    img_enemigo.append(pygame.image.load('img/enemigo.png'))
    enemigo_x.append(random.randint(0, 736))
    enemigo_y.append(random.randint(50, 200))
    enemigo_x_cambio.append(0.5)
    enemigo_y_cambio.append(50)

#Variables de la bala
img_bala = pygame.image.load('img/bala.png')
bala_x = 0
bala_y = 500
bala_x_cambio = 0
bala_y_cambio = 2
bala_visible = False

#Variable puntaje
puntaje = 0
fuente = pygame.font.Font('freesansbold.ttf', 32)
texto_x = 10
texto_y = 10

#Texto final de juego
fuente_final = pygame.font.Font('freesansbold.ttf', 40)

def texto_final():
    mi_texto_final = fuente_final.render("Fin del Juego", True, (255, 255, 255))
    pantalla.blit(mi_texto_final, (260, 200))

#Funcion  mostrar puntaje
def mostrat_puntaje(x, y):
    texto = fuente.render(f"Puntaje: {puntaje}", True, (255, 255, 255))
    pantalla.blit(texto, (x, y))

#Funcion jugador
def jugador(x, y):
    pantalla.blit(img_jugador, (x, y))

#Funcion enemigo
def enemigo(x, y, ene):
    pantalla.blit(img_enemigo[ene], (x, y))

#Funcion disparar bala
def disparar_bala(x, y):
    global bala_visible
    bala_visible = True
    pantalla.blit(img_bala, (x + 16, y+ 10))

#Funcion para detectar colicion
def hay_colision(x_1, y_1, x_2, y_2):
    distancia = math.sqrt(math.pow(x_1 - x_2, 2) + math.pow(y_1 - y_2, 2))
    if distancia < 27:
        return True
    else:
        return False

#Loop del juego
se_ejecuta = True
while se_ejecuta:

    #Imagen de fondo
    pantalla.blit(fondo, (0,0))

    #Iterar eventos
    for event in pygame.event.get():

        #Evento cerrar
        if event.type == pygame.QUIT:
            se_ejecuta = False

        #Evento presionar teclas
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                jugador_x_cambio = -1
            if event.key == pygame.K_RIGHT:
                jugador_x_cambio = 1
            if event.key == pygame.K_SPACE:
                sonido_bala = mixer.Sound('sonido/disparo.mp3')
                sonido_bala.play()
                if not bala_visible:
                    bala_x = jugador_x
                    disparar_bala(bala_x, bala_y)

        #Evento soltar flechas
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                jugador_x_cambio = 0

    #Modificar ubicacion del jugador
    jugador_x += jugador_x_cambio

    #Mantener dentro de bordes al jugador
    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >= 736:
        jugador_x = 736

    # Modificar ubicacion del enemigo
    for e in range(cantidad_enemigos):

        #Fin del juego
        if enemigo_y[e] > 500:
            for k in range(cantidad_enemigos):
                enemigo_y[k] = 1000
            texto_final()
            break

        enemigo_x[e] += enemigo_x_cambio[e]

        # Mantener dentro de bordes al enemigo
        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e] = 0.5
            enemigo_y[e] += enemigo_y_cambio[e]
        elif enemigo_x[e] >= 736:
            enemigo_x_cambio[e] = -0.5
            enemigo_y[e] += enemigo_y_cambio[e]

        # Colision
        colision = hay_colision(enemigo_x[e], enemigo_y[e], bala_x, bala_y)
        if colision:
            sonido_colision = mixer.Sound('sonido/Golpe.mp3')
            sonido_colision.play()
            bala_y = 500
            bala_visible = False
            puntaje += 1
            enemigo_x[e] = random.randint(0, 736)
            enemigo_y[e] = random.randint(50, 200)

        # Llamada al enemigo
        enemigo(enemigo_x[e], enemigo_y[e], e)

    #Movimiento bala
    if bala_y <= -64:
        bala_y = 500
        bala_visible = False

    if bala_visible:
        disparar_bala(bala_x, bala_y)
        bala_y -= bala_y_cambio



    #Llamada al jugador
    jugador(jugador_x, jugador_y)

    #Llamar al puntaje
    mostrat_puntaje(texto_x, texto_y)

    #Actualizar
    pygame.display.update()