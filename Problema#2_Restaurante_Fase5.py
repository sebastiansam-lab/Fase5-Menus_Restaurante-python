# Sebastian Sanchez
# 213022B_2204
# Gestión de promociones en el menú de un restaurante
# Autoria Propia

def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral.
    """
    porcentaje_descuento = 0.15

    # Evalúa ambas condiciones: categoría coincidente y precio base mayor al umbral
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral:
        descuento = precio_base * porcentaje_descuento
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


def mostrar_menu_promocional(matriz_menu, categoria_objetivo, umbral):
    """
    Recorre la matriz del menú, calcula el precio final de cada producto
    y muestra el reporte en consola.
    """
    print("=" * 70)
    print("REPORTE DE PROMOCIONES DEL MENU")
    print(
        f"Promocion: 15% dcto en '{categoria_objetivo}' con precio > ${umbral:,.0f}")
    print("=" * 70)
    print(f"{'PRODUCTO':<24} | {'PRECIO BASE':>13} | {'PRECIO FINAL':>13} | {'ESTADO'}")
    print("-" * 70)

    for producto in matriz_menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral
        )

        estado = "15% dcto" if precio_final < precio_base else "Precio base"

        print(
            f"{nombre:<24} | ${precio_base:>12,.0f} | ${precio_final:>12,.0f} | {estado}")

    print("=" * 70)


def main():
    # Matriz con formato [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Ceviche de Camaron", "Entrada", 28000],
        ["Paella Valenciana", "Plato fuerte", 48000],
        ["Ajiaco Tipico", "Plato fuerte", 32000],
        ["Lasagna", "Plato fuerte", 26000],
        ["Limonada", "Bebida", 12000],
        ["torta de chocolate", "Postre", 18000],
        ["Salmon", "Plato fuerte", 45000]
    ]

    categoria_objetivo = "Plato fuerte"
    umbral_precio = 30000

    mostrar_menu_promocional(menu, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()
