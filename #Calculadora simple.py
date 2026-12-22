#Calculadora simple
operation = input("Por favor, introduce la operación que deseas realizar (suma, resta, multiplicación o división): ")
number = int(input("Introduce un número: "))
number2 = int(input("Introduce otro número: "))

#Suma y resta
suma = number + number2
resta = number - number2

#Multiplicación y división
multiplicacion = number * number2
division = number / number2

#Resultado
if operation == "suma":
    print("El resultado de la suma es: ", suma) 
elif operation == "resta":
    print("El resultado de la resta es:", resta)
elif operation == "multiplicacion":
    print("El resultado de la multiplicación es:", multiplicacion)
elif operation == "division":
        print("El resultado de la división es:", division)
else:
    print("Operación no válida")