my_list = []
counter = 0

while counter < 10:
    my_list.append(int(input("Ingrese un numero: ")))
    counter += 1

num_mayor = my_list[0]

for i, value in enumerate(my_list):
    if value > num_mayor:
        num_mayor = value

print(f"{my_list}. El mas alto fue {num_mayor}")