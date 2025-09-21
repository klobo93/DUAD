def menu_principal():
    flag = True
    num_actual = 0
    while flag:
        print("\n-----------------------------------\n")
        try:
            if num_actual != 0:
                num_a = num_actual
                print(f"Valor actual: {num_actual}\n\n")
            else:
                num_a = float(input(f"Valor actual: {num_actual}\n\nIngrese valor 1: "))
            num_operacion = int(input(f"Que operacion desea realizar?:\n1. Sumar\n2. Restar\n3. Multiplicar\n4. Dividir\n5. Borrar Resultado\n6. Salir\n\n"))

            match num_operacion:
                case 1:
                    num_b = float(input("Ingrese valor 2: "))
                    num_actual = suma(num_a, num_b)
                case 2:
                    num_b = float(input("Ingrese valor 2: "))
                    num_actual = resta(num_a, num_b)
                case 3:
                    num_b = float(input("Ingrese valor 2: "))
                    num_actual = multiplicacion(num_a, num_b)
                case 4:
                    num_b = float(input("Ingrese valor 2: "))
                    num_actual = division(num_a, num_b)
                case 5:
                    num_actual = 0
                    print("Resultado borrado")
                case 6:
                    flag = False
                    print("Hasta Luego!")
                case _:
                    print("La operacion elegida no es valida. Intente de nuevo")
        except ValueError as e:
            print(f"Valor ingresado no es valido: {e}\nIntente de nuevo\n")

def suma(num_a,num_b):
    return num_a + num_b

def resta(num_a,num_b):
    return num_a - num_b

def multiplicacion(num_a,num_b):
    return num_a * num_b

def division(num_a,num_b):
    try:
        return num_a / num_b
    except ZeroDivisionError:
        print("Error: No es posible dividir entre cero")
        return num_a

def main():
    try:
        menu_principal()
    except Exception as e:
        print(f"Error en main: {e}")   

main()