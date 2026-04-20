import pygame
import sys
import random
from busqueda import dfs

pygame.init()
TAMANO_CELDA = 120
MARGEN = 20

COLOR_FONDO = (255, 255, 255)
COLOR_REJILLA = (0, 0, 0)
COLOR_INICIO = (0, 200, 0)
COLOR_META = (200, 0, 0)
COLOR_CAMINO = (255, 200, 0)

def obtener_entradas():
    while True:
        try:
            valores = input().strip().split()
            if len(valores) != 6:
                raise ValueError("Ingrese exactamente 6 valores separados por espacios.")
            filas, columnas, fi, ci, fm, cm = map(int, valores)
            if filas <= 0 or columnas <= 0:
                raise ValueError("filas y columnas deben ser mayores que 0.")
            if not (0 <= fi < filas and 0 <= ci < columnas):
                raise ValueError("posición de inicio fuera de rango.")
            if not (0 <= fm < filas and 0 <= cm < columnas):
                raise ValueError("posición de meta fuera de rango.")
            if (fi, ci) == (fm, cm):
                raise ValueError("Inicio y meta no pueden coincidir.")
            return filas, columnas, fi, ci, fm, cm
        except ValueError as error:
            print(f"Error: {error}")

# INPUT
filas, columnas, fi, ci, fm, cm = obtener_entradas()
fuente = pygame.font.SysFont(None, 36)

# GRID
salto_maximo = max(1, max(filas, columnas) - 1)
cuadricula = [[random.randint(1, salto_maximo) for _ in range(columnas)] for _ in range(filas)]

inicio = (fi, ci)
meta = (fm, cm)

camino_dfs = None
num_movimientos = None

ANCHO = columnas * TAMANO_CELDA + MARGEN * 2
ALTO = filas * TAMANO_CELDA + MARGEN * 2

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Laberinto Saltarín - DFS")

# 🔥 USAR DFS CORRECTO
def ejecutar_dfs():
    global camino_dfs, num_movimientos

    resultado = dfs(inicio, meta, cuadricula)

    if resultado:
        camino_dfs = resultado
        num_movimientos = len(resultado) - 1
    else:
        camino_dfs = None
        num_movimientos = None

# Ejecutar una vez
ejecutar_dfs()
print(num_movimientos if num_movimientos is not None else "no hay solución")

# 🎨 DIBUJAR
def dibujar():
    pantalla.fill(COLOR_FONDO)

    for f in range(filas):
        for c in range(columnas):
            x = c * TAMANO_CELDA + MARGEN
            y = f * TAMANO_CELDA + MARGEN
            pos = (f, c)

            # camino DFS
            if camino_dfs and pos in camino_dfs and pos != inicio and pos != meta:
                pygame.draw.rect(pantalla, COLOR_CAMINO, (x, y, TAMANO_CELDA, TAMANO_CELDA))

            # inicio/meta
            if pos == inicio:
                pygame.draw.rect(pantalla, COLOR_INICIO, (x, y, TAMANO_CELDA, TAMANO_CELDA))
            elif pos == meta:
                pygame.draw.rect(pantalla, COLOR_META, (x, y, TAMANO_CELDA, TAMANO_CELDA))

            pygame.draw.rect(pantalla, COLOR_REJILLA, (x, y, TAMANO_CELDA, TAMANO_CELDA), 2)

            texto = fuente.render("G" if pos == meta else str(cuadricula[f][c]), True, (0, 0, 0))
            pantalla.blit(texto, (x + 50, y + 45))

    if num_movimientos is not None:
        texto = fuente.render(f"Movimientos: {num_movimientos}", True, (0, 150, 0))
    else:
        texto = fuente.render("No hay solución", True, (200, 0, 0))

    pantalla.blit(texto, (MARGEN, MARGEN))

# LOOP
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