import pygame
import sys
from busqueda import dfs_profundidad

pygame.init()
TAMANO_CELDA = 120
MARGEN = 20

COLOR_FONDO = (255, 255, 255)
COLOR_REJILLA = (0, 0, 0)
COLOR_INICIO = (0, 200, 0)
COLOR_META = (200, 0, 0)
COLOR_CAMINO = (255, 200, 0)

def leer_archivo(ruta):
    with open(ruta, "r") as f:
        lineas = f.read().strip().split("\n")

    datos = list(map(int, lineas[0].split()))
    filas, columnas, fi, ci, fm, cm = datos

    cuadricula = []
    for i in range(1, 1 + filas):
        fila = list(map(int, lineas[i].split()))
        cuadricula.append(fila)

    return filas, columnas, (fi, ci), (fm, cm), cuadricula

filas, columnas, inicio, meta, cuadricula = leer_archivo("input.txt")

fuente = pygame.font.SysFont(None, 36)

camino_dfs = None
num_movimientos = None

ANCHO = columnas * TAMANO_CELDA + MARGEN * 2 
ALTO = filas * TAMANO_CELDA + MARGEN * 2 

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Laberinto Saltarín")

def ejecutar_dfs():
    global camino_dfs, num_movimientos

    resultado = dfs_profundidad(inicio, meta, cuadricula)

    if resultado:
        camino_dfs = resultado
        num_movimientos = len(resultado) - 1
    else:
        camino_dfs = None
        num_movimientos = None

ejecutar_dfs()
print(num_movimientos if num_movimientos is not None else "no hay solución")

def dibujar():
    pantalla.fill(COLOR_FONDO)

    for f in range(filas):
        for c in range(columnas):
            x = c * TAMANO_CELDA + MARGEN
            y = f * TAMANO_CELDA + MARGEN
            pos = (f, c)

            if camino_dfs and pos in camino_dfs and pos != inicio and pos != meta:
                pygame.draw.rect(pantalla, COLOR_CAMINO, (x, y, TAMANO_CELDA, TAMANO_CELDA))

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

    pantalla.blit(texto, (MARGEN, 0))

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