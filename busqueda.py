# DFS limitado
def dfs_con_limite(nodo_actual, meta, cuadricula, visitados, limite):
    if nodo_actual == meta:
        return [nodo_actual]

    if limite <= 0:
        return None

    visitados.add(nodo_actual)

    fila, columna = nodo_actual
    salto = cuadricula[fila][columna]

    movimientos = [
        (fila + salto, columna),
        (fila - salto, columna),
        (fila, columna + salto),
        (fila, columna - salto)
    ]

    for nueva_fila, nueva_columna in movimientos:
        if (0 <= nueva_fila < len(cuadricula) and
            0 <= nueva_columna < len(cuadricula[0]) and
            (nueva_fila, nueva_columna) not in visitados):

            camino = dfs_con_limite(
                (nueva_fila, nueva_columna),
                meta,
                cuadricula,
                visitados,
                limite - 1
            )

            if camino:
                return [nodo_actual] + camino

    visitados.remove(nodo_actual)
    return None


# IDDFS
def dfs_profundidad(inicio, meta, cuadricula):
    limite = 0

    while True:
        visitados = set()

        resultado = dfs_con_limite(inicio, meta, cuadricula, visitados, limite)

        if resultado is not None:
            return resultado
        limite += 1

        if limite > len(cuadricula) * len(cuadricula[0]):
            return None