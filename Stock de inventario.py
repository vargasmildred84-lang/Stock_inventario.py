#Lorena Mildred Vargas Losada
#00000000
#Grupo 213022_744
#Programa de Ingenieria de IA y Ciencia de Datos 
#Autoria: Propia 
#Solucion problema 3 "Stock_inventario"
# 
# Inventario: [código, nombre, stock actual, stock mínimo requerido]
inventario_actual = [
    ["A001", "Arroz 500 grs", 3, 10],
    ["A002", "Aceite 1 L", 8, 8],
    ["A003", "Azúcar 500 grs", 25, 12],
    ["A004", "Sal 500 grs", 0, 10],
    ["A005", "Frijol 500 grs", 4, 10],
    # Filas de prueba (casos borde): deben mostrar error de datos no válidos
    ["A006", "Prueba negativa", -5, 10],
    ["A007", "Prueba texto", "abc", 10],
    # Artículo real
    ["A008", "Lenteja 500 grs", 5, 8],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo_requerido):
    """Devuelve la cantidad a pedir de un artículo.

    Si el stock actual es menor que el stock mínimo requerido,
    pide la diferencia. Si es mayor o igual, no se pide nada (0).
    """
    if stock_actual < stock_minimo_requerido:
        return stock_minimo_requerido - stock_actual
    else:
        return 0


def datos_validos(stock_actual, stock_minimo_requerido):
    """Verifica que los dos stocks sean números no negativos."""
    son_numeros = isinstance(stock_actual, (int, float)) and isinstance(stock_minimo_requerido, (int, float))
    if not son_numeros:
        return False
    return stock_actual >= 0 and stock_minimo_requerido >= 0


def mostrar_informe(inventario):
    """Muestra el código, el nombre y la cantidad a pedir de cada artículo."""
    print("INFORME DE REABASTECIMIENTO")
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo_requerido = articulo[3]

        if not datos_validos(stock_actual, stock_minimo_requerido):
            print(f"{codigo} | {nombre} | Error: datos de stock no válidos")
            continue

        cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo_requerido)

        if cantidad_a_pedir > 0:
            mensaje = "Requiere pedido"
        else:
            mensaje = "Stock suficiente: no requiere pedido"

        print(f"{codigo} | {nombre} | Cantidad a pedir: {cantidad_a_pedir} | {mensaje}")


mostrar_informe(inventario_actual)
