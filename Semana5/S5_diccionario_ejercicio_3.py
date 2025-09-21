list_of_keys = ['access_level', 'age']
employee = {'name': 'John', 'email': 'john@ecorp.com', 'access_level': 5, 'age': 28}

for i, value in enumerate(list_of_keys):
    if employee.get(value) != "None":
        employee.pop(value)

print(employee)