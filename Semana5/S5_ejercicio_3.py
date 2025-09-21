my_list = [4, 3, 6, 1, 7]

list_last_position = len(my_list)-1

first_value = my_list[0]

my_list[0] = my_list[list_last_position]
my_list[list_last_position] = first_value

print(my_list)