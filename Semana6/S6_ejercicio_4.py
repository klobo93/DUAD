def get_string_reverse(my_string):
    string_position = len(my_string)-1
    reverse_string = ""

    while string_position >= 0:
        reverse_string += my_string[string_position]
        string_position -= 1
    return reverse_string

def main():
    print(get_string_reverse("string de prueba"))

main()