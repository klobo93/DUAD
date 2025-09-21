contador, suma, num= 0,0,0

while contador < 100:
    num = int(input(f"#{contador + 1} Ingrese un numero: "))
    suma += num
    contador += 1

print(f"La suma de todos los numeros es: {suma}")