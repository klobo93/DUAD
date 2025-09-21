import math

def is_prime(num):
    if num <= 1:
        return False

    sqr_root_num = math.sqrt(num)
    is_prime = True

    count = 2
    while count <= sqr_root_num:
        if num % count == 0:
            is_prime = False
            break
        count += 1

    return is_prime


def get_new_list(my_list):
    new_list = []

    for value in my_list:
        if is_prime(value):
            new_list.append(value)
    
    return new_list


def main():
    my_list = [1, 4, 6, 7, 13, 9, 67]
    print(f"Esta es la lista de numeros primos: {get_new_list(my_list)}")

main()