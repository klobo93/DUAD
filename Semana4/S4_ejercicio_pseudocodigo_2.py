tiempo_segundos = int(input("Ingrese un tiempo en segundos: "))
tiempo_faltante = 0

if tiempo_segundos < 600:
    tiempo_faltante = 600 - tiempo_segundos
    print(f"Faltan {tiempo_faltante} segundos para llegar a los 10 minutos.")
else:
    print("Mayor")