contador, valor_genero, total_hombres, total_mujeres, porcentaje_hombres, porcentaje_mujeres = (0,)*6

while contador < 6:
    valor_genero = int(input("Ingrese 1 si usted es mujer o 2 si usted es hombre: "))
    if valor_genero == 1:
        total_mujeres += 1
    else:
        total_hombres += 1
    contador += 1

porcentaje_mujeres = (total_mujeres / (total_mujeres + total_hombres))*100
porcentaje_hombres = (total_hombres / (total_mujeres + total_hombres))*100

print(f"El porcentaje de mujeres es {porcentaje_mujeres}%. Mientras que el porcentaje de hombres es {porcentaje_hombres}%")