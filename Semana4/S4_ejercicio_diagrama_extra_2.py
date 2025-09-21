num = int(input("Ingrese un numero: "))
resultado = ""

if num % 3 == 0:
    resultado += "Fizz"

if num % 5 == 0:
    resultado += "Buzz"

print(resultado)