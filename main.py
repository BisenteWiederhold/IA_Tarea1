import pygame
import sys
import random

#CONFIG 
#Colores en formato RGB 
TAM_CELDA = 80  #Pixeles por celda 
COLOR_FONDO = (255, 255, 255) 
COLOR_GRID = (0, 0, 0)
COLOR_INICIO = (0, 200, 0)
COLOR_META = (200, 0, 0)
COLOR_JUGADOR = (0, 100, 255)

def obtener_inputs():
    while True:
        try:
            sys.stdout.flush()
            valores = input().strip().split()
            if len(valores) != 6:
                raise ValueError("Ingrese exactamente 6 valores separados por espacios.")

            m, n, inicio_fila, inicio_col, meta_fila, meta_col = map(int, valores)

            if m <= 0 or n <= 0:
                raise ValueError("Las filas y columnas deben ser mayores que 0.")
            if not (0 <= inicio_fila < m and 0 <= inicio_col < n):
                raise ValueError("La posición de inicio está fuera de rango.")
            if not (0 <= meta_fila < m and 0 <= meta_col < n):
                raise ValueError("La posición de meta está fuera de rango.")
            if (inicio_fila, inicio_col) == (meta_fila, meta_col):
                raise ValueError("Inicio y meta no pueden ser la misma posición.")

            return m, n, inicio_fila, inicio_col, meta_fila, meta_col
        except ValueError as error:
            print(f"Error: {error}")

# Obtener datos del usuario desde la terminal
m, n, inicio_fila, inicio_col, meta_fila, meta_col = obtener_inputs()

#Iniciailizar Pygame y fuente para el texto 
pygame.init()
font = pygame.font.SysFont(None, 36)

#LABERINTO
FILAS = m
COLUMNAS = n

# Números aleatorios basados en el tamaño del grid
max_salto = max(1, max(m, n) - 1)
grid = [[random.randint(1, max_salto) for _ in range(COLUMNAS)] for _ in range(FILAS)]

# Posiciones de inicio, meta y jugador 
inicio = (inicio_fila, inicio_col)
meta = (meta_fila, meta_col)
jugador = list(inicio)

#Dimensiones de la ventana
m_grid, n_grid = len(grid), len(grid[0])

# Ajustar tamaño de la ventana para incluir un margen
WIDTH = n_grid * TAM_CELDA + 100
HEIGHT = m_grid * TAM_CELDA + 100

# Centrar el grid en la pantalla
offset_x = (WIDTH - n_grid * TAM_CELDA) // 2
offset_y = (HEIGHT - m_grid * TAM_CELDA) // 2

# Crear ventana
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Laberinto Saltarín")

#Funciones para dibujar el laberinto y el jugador

def dibujar():
    screen.fill(COLOR_FONDO)

    for i in range(m_grid):
        for j in range(n_grid):
            x = j * TAM_CELDA + offset_x
            y = i * TAM_CELDA + offset_y
            rect = pygame.Rect(x, y, TAM_CELDA, TAM_CELDA)

            
            if (i, j) == inicio:
                surface = pygame.Surface((TAM_CELDA, TAM_CELDA), pygame.SRCALPHA)
                pygame.draw.rect(surface, (*COLOR_INICIO, 150), surface.get_rect()) 
                screen.blit(surface, (x, y)) 
            elif (i, j) == tuple(jugador): 
                surface = pygame.Surface((TAM_CELDA, TAM_CELDA), pygame.SRCALPHA) 
                pygame.draw.rect(surface, (*COLOR_JUGADOR, 150), surface.get_rect()) 
                screen.blit(surface, (x, y)) 

            # Dibujar borde de la casilla
            pygame.draw.rect(screen, COLOR_GRID, rect, 2)

            # Mostrar texto
            if (i, j) == meta:
                texto = font.render('G', True, (0, 0, 0))
            else:
                texto = font.render(str(grid[i][j]), True, (0, 0, 0))
            screen.blit(texto, (x + 30, y + 25))

# Bucle principal de Pygame
running = True
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    dibujar()
    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()