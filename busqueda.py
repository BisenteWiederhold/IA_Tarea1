

def dfs(nodo_actual, meta, cuadricula, visitados=None):
    if visitados is None:
        visitados = set()

    if nodo_actual == meta:
        return [nodo_actual]

    visitados.add(nodo_actual)

    fila, columna = nodo_actual
    salto = cuadricula[fila][columna] 

    # movimientos con salto
    movimientos = [
        (fila + salto, columna),  # abajo
        (fila - salto, columna),  # arriba
        (fila, columna + salto),  # derecha
        (fila, columna - salto)   # izquierda
    ]

    for nueva_fila, nueva_columna in movimientos:
        if (0 <= nueva_fila < len(cuadricula) and
            0 <= nueva_columna < len(cuadricula[0]) and
            (nueva_fila, nueva_columna) not in visitados):

            camino = dfs((nueva_fila, nueva_columna), meta, cuadricula, visitados)
            if camino:
                return [nodo_actual] + camino

    return None