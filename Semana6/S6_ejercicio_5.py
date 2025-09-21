def get_Caps(my_string):
    caps_count = 0

    for letter in my_string:
        if letter.isupper():
            caps_count += 1
    return caps_count


def get_lower_case(my_string):
    lower_count = 0

    for letter in my_string:
        if letter.islower():
            lower_count += 1
    return lower_count


def main():
    my_string = "String de Prueba"
    print(f"El string {my_string} tiene {get_Caps(my_string)} mayusculas y {get_lower_case(my_string)} minusculas.")

main()