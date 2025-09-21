valor_numero = int(input("Ingrese un numero: "))
contador = 1
valor_total = 0

if valor_numero != 0:
    while (contador <= valor_numero):
        valor_total = valor_total + contador
        contador += 1
else:
    valor_total = 0

print(valor_total)