import random

numero_secreto = random.randint(1,10)

numero_usuario = 0
success = False

while (not success):
    numero_usuario = int(input ("Por favor ingrese un numero del 1 al 10: "))
    if (numero_usuario==numero_secreto):
        success = True
        print("Felicidades! Adivinaste el numero secreto.")
    else:
        print("Fallaste! Ese no era el numero secreto. Intentalo de nuevo.")

