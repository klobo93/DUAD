primero, segundo, mayor, menor = int(input("Ingrese el primer numero: ")), int(input("Ingrese el segundo numero: ")), 0, 0

if primero > segundo:
    mayor = primero
    menor = segundo
else:
    menor = primero
    mayor = segundo

print(f"El numero menor es: {menor}. Mientras que el numero mayor es: {mayor}")

