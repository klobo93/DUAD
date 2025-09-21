lista_numeros = [input("Ingrese el primer numero: "), input("Ingrese el segundo numero: "), input("Ingrese el tercer numero: ")]
mayor = 0

for valor in lista_numeros:
    if (int(valor) > int(mayor)):
        mayor = valor

print(f"El numero mayor es {mayor}")