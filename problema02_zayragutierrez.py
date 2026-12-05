# Matriz con los productos del restaurante
MENU = [
    ["Hamburguesa", "Platos fuertes", 25000],
    ["Pizza personal", "Platos fuertes", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Ensalada Cesar", "Entradas", 15000],
    ["Pasta Alfredo", "Platos fuertes", 28000],
    ["Brownie", "Postres", 9000]
]

# Datos de la promocion
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL = 20000
DESCUENTO = 0.15


# Funcion para calcular el precio final
def calcular_precio_final(producto):
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los resultados
print("PROMOCION DEL RESTAURANTE")
print("------------------------------------------")

for producto in MENU:
    nombre = producto[0]
    precio_base = producto[2]

    precio_final = calcular_precio_final(producto)

    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", round(precio_final))
    print("------------------------------------------")

#pausa para mostrar 
input("Presiona Enter para salir...")