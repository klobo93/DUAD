cantidad_notas = int(input("Cuantas notas tiene?: "))
contador = 0
cantidad_notas_aprobadas = 0
cantidad_notas_desaprobadas = 0
promedio_notas = 0
suma_aprobadas = 0
promedio_aprobadas = 0
promedio_desaprobadas = 0
suma_desaprobadas = 0
lista_notas = []

while (contador < cantidad_notas):
    lista_notas.append(input(f"Ingrese la nota #{contador+1}: "))
    contador += 1

for valor in lista_notas:
    if (int(valor) >= 70):
        cantidad_notas_aprobadas += 1
        suma_aprobadas += int(valor)
    else:
        cantidad_notas_desaprobadas += 1
        suma_desaprobadas += int(valor)

print(f"Cantidad de notas aprobadas: {cantidad_notas_aprobadas}")
print(f"Cantidad de notas desaprobadas: {cantidad_notas_desaprobadas}")
print(f"Promedio de todas las notas es: {(suma_aprobadas+suma_desaprobadas)/cantidad_notas}")
print(f"Promedio de notas aprobadas: {suma_aprobadas/cantidad_notas_aprobadas}")
print(f"Promedio de notas desaprobadas: {suma_desaprobadas/cantidad_notas_desaprobadas}")