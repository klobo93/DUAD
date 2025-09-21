precio_de_producto = int(input("Ingrese el precio del producto: "))
descuento = 0.2
precio_final = 0

if (precio_de_producto < 100):
    descuento = precio_de_producto * 0.02
else:
    descuento = precio_de_producto * 0.1

precio_final = precio_de_producto - descuento

print(f"El precio final para este producto es de {precio_final}")