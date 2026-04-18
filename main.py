import pygame
import sys
import random

#CONFIG
#Colores en formato RGB
TAMANO_CELDA = 80  #Pixeles por celda
COLOR_FONDO = (255, 255, 255)
COLOR_REJILLA = (0, 0, 0)
COLOR_INICIO = (0, 200, 0)
COLOR_META = (200, 0, 0)
COLOR_JUGADOR = (0, 100, 255)

def obtener_entradas():
    while True:
        try:
            sys.stdout.flush()
            valores = input().strip().split()
            if len(valores) != 6:
                raise ValueError("Ingrese exactamente 6 valores separados por espacios.")

            filas, columnas, fila_inicio, columna_inicio, fila_meta, columna_meta = map(int, valores)

            if filas <= 0 or columnas <= 0:
                raise ValueError("filas y columnas deben ser mayores que 0.")
            if not (0 <= fila_inicio < filas and 0 <= columna_inicio < columnas):
                raise ValueError("posición de inicio está fuera de rango.")
            if not (0 <= fila_meta < filas and 0 <= columna_meta < columnas):
                raise ValueError("posición de meta está fuera de rango.")
            if (fila_inicio, columna_inicio) == (fila_meta, columna_meta):
                raise ValueError("Inicio y meta no pueden ser la misma posición.")

            return filas, columnas, fila_inicio, columna_inicio, fila_meta, columna_meta
        except ValueError as error:
            print(f"Error: {error}")

# Obtener datos del usuario desde la terminal
filas, columnas, fila_inicio, columna_inicio, fila_meta, columna_meta = obtener_entradas()

#Inicializar Pygame y fuente para el texto
pygame.init()
fuente = pygame.font.SysFont(None, 36)

#LABERINTO
FILAS = filas
COLUMNAS = columnas

# Números aleatorios basados en el tamaño de la cuadricula
salto_maximo = max(1, max(filas, columnas) - 1)
cuadricula = [[random.randint(1, salto_maximo) for _ in range(COLUMNAS)] for _ in range(FILAS)]

# Posiciones de inicio, meta y jugador
inicio = (fila_inicio, columna_inicio)
meta = (fila_meta, columna_meta)
jugador = list(inicio)

#Dimensiones de la ventana
filas_cuadricula, columnas_cuadricula = len(cuadricula), len(cuadricula[0])

# Ajustar tamaño de la ventana para incluir un margen
ANCHO = columnas_cuadricula * TAMANO_CELDA + 100
ALTO = filas_cuadricula * TAMANO_CELDA + 100

# Centrar la cuadricula en la pantalla
desplazamiento_x = (ANCHO - columnas_cuadricula * TAMANO_CELDA) // 2
desplazamiento_y = (ALTO - filas_cuadricula * TAMANO_CELDA) // 2

# Crear ventana
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Laberinto Saltarín")

#Funciones para dibujar el laberinto y el jugador

def dibujar():
    pantalla.fill(COLOR_FONDO)

    for fila in range(filas_cuadricula):
        for columna in range(columnas_cuadricula):
            x = columna * TAMANO_CELDA + desplazamiento_x
            y = fila * TAMANO_CELDA + desplazamiento_y
            rectangulo = pygame.Rect(x, y, TAMANO_CELDA, TAMANO_CELDA)

            if (fila, columna) == inicio:
                superficie = pygame.Surface((TAMANO_CELDA, TAMANO_CELDA), pygame.SRCALPHA)
                pygame.draw.rect(superficie, (*COLOR_INICIO, 150), superficie.get_rect())
                pantalla.blit(superficie, (x, y))
            elif (fila, columna) == tuple(jugador):
                superficie = pygame.Surface((TAMANO_CELDA, TAMANO_CELDA), pygame.SRCALPHA)
                pygame.draw.rect(superficie, (*COLOR_JUGADOR, 150), superficie.get_rect())
                pantalla.blit(superficie, (x, y))

            # Dibujar borde de la casilla
            pygame.draw.rect(pantalla, COLOR_REJILLA, rectangulo, 2)

            # Mostrar texto
            if (fila, columna) == meta:
                texto = fuente.render('G', True, (0, 0, 0))
            else:
                texto = fuente.render(str(cuadricula[fila][columna]), True, (0, 0, 0))
            pantalla.blit(texto, (x + 30, y + 25))

# Bucle principal de Pygame
ejecutando = True
reloj = pygame.time.Clock()
while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    dibujar()
    pygame.display.flip()
    reloj.tick(30)

pygame.quit()
sys.exit()