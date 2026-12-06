# Matriz del menú: [Nombre del producto, Categoría, Precio base]

menu = [
    ["Hamburguesa", "Comida", 18000],
    ["Pizza", "Comida", 25000],
    ["Ensalada", "Saludable", 15000],
    ["Jugo Natural", "Bebida", 8000],
    ["Café", "Bebida", 5000],
    ["Postre", "Dulce", 12000]
]

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * 0.15
        return precio_base - descuento
    return precio_base

# Parámetros de la promoción
categoria_objetivo = "Comida"
umbral = 20000

# Mostrar resultados
print("PRODUCTOS DEL MENÚ")
print("-" * 50)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria,
        precio_base,
        categoria_objetivo,
        umbral
    )

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Precio final: ${precio_final:,.0f}")
    print("-" * 50)
