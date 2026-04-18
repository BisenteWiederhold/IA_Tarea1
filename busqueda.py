# DFS simple recursivo para encontrar camino en cuadricula

def dfs(nodo_actual, meta, cuadricula, visitados=None):
    if visitados is None:
        visitados = set()

    if nodo_actual == meta:
        return [nodo_actual]

    visitados.add(nodo_actual)

    # Obtener vecinos (arriba, abajo, izquierda, derecha)
    fila, columna = nodo_actual
    direcciones = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for df, dc in direcciones:
        nueva_fila, nueva_columna = fila + df, columna + dc
        if (0 <= nueva_fila < len(cuadricula) and 0 <= nueva_columna < len(cuadricula[0]) and
            (nueva_fila, nueva_columna) not in visitados and cuadricula[nueva_fila][nueva_columna] >= 0):  # Asumiendo >=0 es transitable
            camino = dfs((nueva_fila, nueva_columna), meta, cuadricula, visitados)
            if camino:
                return [nodo_actual] + camino

    return None
