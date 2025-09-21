def get_sum_nums(num_list):
    sum = 0
    for value in num_list:
        sum += int(value)
    return sum


def main():
    num_list = [4, 6, 2, 29]
    print(f"La suma de los numeros de la lista es {get_sum_nums(num_list)}")

main()