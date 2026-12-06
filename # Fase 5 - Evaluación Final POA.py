# Fase 5 - Evaluación Final POA
# Problema 3: Reabastecimiento de inventario

# Matriz: [Código, Nombre, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Cuaderno",   20, 30],
    ["A002", "Lapicero",   50, 40],
    ["A003", "Borrador",    5, 15],
    ["A004", "Regla",      12, 12],
    ["A005", "Marcador",    3, 10],
    ["A006", "Carpeta",    25, 20],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_informe(matriz):
    """Recorre la matriz e imprime la cantidad a pedir por artículo."""
    print("=== INFORME DE REABASTECIMIENTO ===")
    for fila in matriz:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre}: pedir {cantidad} unidades")


mostrar_informe(inventario)