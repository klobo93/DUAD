variable_global = 10

def change_variable_value(): #Se cambia el valor de una variable global desde una funcion
    global variable_global #Vi que en el video a Alek le funcionaba cambiar el valor de una variable global desde la funcion, sin embargo a mi no me deja hacerlo a menos que le diga que esa variable es global, segun research que hice en internet, parece que python no entiende a la primera que es una variable global, si no que como esta dentro de una funcion, el cree en primera instancia que es una variable local (aunque no este definida), por lo tanto en esta linea especifico que la variable es global.
    print(f"Valor original de la variable global es {variable_global}")
    variable_global += 10
    print(f"El nuevo valor de la variable global es {variable_global}")

change_variable_value()

def set_local_variable_value():
    variable_local = 500

print(variable_local)#se intenta -desde afuera- imprimir una variable definida de forma local en la funcion set_local_variable_value(), pero falla ya que el scope de la variable es local.