# Nombre: Brayan Orozco Gonzalez
# Grupo: 213022_19
# Programa: Fundamentos de programación
# Codigo Fuente: Autoría propia


# PROBLEMA 3: CONTROL DE INVENTARIO

# 1. Creacion de la matriz de inventario
inventario = [
    [101, "Teclado", 8, 15],
    [102, "Mouse", 20, 12],
    [103, "Monitor", 4, 10],
    [104, "Cable HDMI", 25, 25],
    [105, "Disco SSD", 3, 8]
]


# 2. Funcion para calcular la cantidad a reabastecer
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# 3. Mostrar el informe de reabastecimiento
print("======================================")
print("       INFORME DE INVENTARIO")
print("======================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("--------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Cantidad a solicitar:", cantidad)

print("--------------------------------------")
