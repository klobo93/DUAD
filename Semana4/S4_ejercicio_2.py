name = input("Ingrese su nombre: ")
lastname = input("Ingrese su apellido: ")
age = int(input("Ingrese su edad: "))

if (age<2):
    print(f"{name} {lastname} es un bebe.")
elif (age<10):
    print(f"{name} {lastname} es un niño.")
elif (age<12):
    print(f"{name} {lastname} es un preadolescente.")
elif (age<18):
    print(f"{name} {lastname} es un adolescente.")
elif (age<40):
    print(f"{name} {lastname} es un adulto joven.")
elif (age<65):
    print(f"{name} {lastname} es un adulto.")
else:
    print(f"{name} {lastname} es un adulto mayor.")