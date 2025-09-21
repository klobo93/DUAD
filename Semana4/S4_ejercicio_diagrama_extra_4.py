contador, mayor, num = 0,0,0

while contador < 100:
    num = int(input(f"#{contador +1} Ingrese un numero: "))
    if num > mayor:
        mayor = num
    contador += 1

print("El numero mayor es: {mayor}")