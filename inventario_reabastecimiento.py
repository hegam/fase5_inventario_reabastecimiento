"""
Universidad Nacional Abierta y a Distancia (UNAD)
Curso: Fundamentos de Programación - Código: 213022
Fase 5 - Evaluación Final POA

Problema 3: Auditoría de inventario y decisión de reabastecimiento

Descripción:
Se requiere una herramienta que audite el inventario de una empresa y
determine qué artículos necesitan ser reabastecidos, a partir de una
matriz con la información de cada artículo: [Código, Nombre,
Stock Actual, Stock Mínimo Requerido].
Presentado por: Luis Henry Galindo Moreno
"""


# ============================================================
# ENTRADA: Matriz con la información inicial del inventario
# Formato de cada fila: [Código, Nombre, Stock Actual, Stock Mínimo]
# ============================================================
inventario = [
    ["A001", "Teclado mecánico", 12, 15],
    ["A002", "Mouse óptico", 30, 20],
    ["A003", "Monitor 24 pulgadas", 5, 8],
    ["A004", "Disco SSD 480GB", 18, 10],
    ["A005", "Memoria RAM 8GB", 2, 12],
]


# ============================================================
# PROCESO: función que calcula la cantidad exacta a pedir
# ============================================================
def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad que debe solicitarse para un artículo.

    DECISIONES (lógica de negocio):
      - Si el stock actual es MENOR al stock mínimo requerido,
        la cantidad a pedir es la diferencia (mínimo - actual).
      - Si el stock actual es SUFICIENTE (mayor o igual al mínimo),
        la cantidad a pedir es cero.
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
    return cantidad_a_pedir


def generar_lista_pedidos(matriz_inventario):
    """
    Recorre la matriz de inventario, aplica el módulo de cálculo a
    cada artículo y construye la lista de pedidos, incluyendo
    únicamente los artículos que requieren reabastecimiento.
    """
    lista_pedidos = []
    for articulo in matriz_inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_pedido(stock_actual, stock_minimo)
        if cantidad > 0:
            lista_pedidos.append((codigo, nombre, cantidad))
    return lista_pedidos


# ============================================================
# SALIDA: presentación de resultados
# ============================================================
def mostrar_resultados(lista_pedidos):
    print("=" * 55)
    print("  INFORME DE AUDITORÍA DE INVENTARIO - REABASTECIMIENTO")
    print("=" * 55)

    if not lista_pedidos:
        print("Todos los artículos tienen stock suficiente.")
        print("No se requieren pedidos.")
    else:
        print(f"{'Artículo':<25}{'Cantidad a pedir':>25}")
        print("-" * 55)
        for codigo, nombre, cantidad in lista_pedidos:
            print(f"{nombre:<25}{cantidad:>25}")

    print("=" * 55)


def main():
    print("Matriz de inventario ingresada:")
    print(f"{'Código':<10}{'Nombre':<25}{'Stock Actual':>15}{'Stock Mínimo':>15}")
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        print(f"{codigo:<10}{nombre:<25}{stock_actual:>15}{stock_minimo:>15}")
    print()

    pedidos = generar_lista_pedidos(inventario)
    mostrar_resultados(pedidos)


if __name__ == "__main__":
    main()
