def ordering_string_a_z(my_string):
    ordered_list = []
    temp_string = ""
    final_string = ""

    for index, letter in enumerate(my_string):
        if letter != "-":
            temp_string += letter
        else:
            ordered_list.append(temp_string)
            temp_string=""
            
    ordered_list.append(temp_string)
    ordered_list.sort()

    final_string = '-'.join(ordered_list)
    return final_string


def main():
    my_string = "python-variable-funcion-computadora-monitor"
    print(ordering_string_a_z(my_string))

main()

