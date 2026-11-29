# Se ingresa por teclado un número positivo de uno o dos dígitos (1..99)
# mostrar un mensaje indicando si el número tiene uno o dos dígitos.
# (Tener en cuenta que condición debe cumplirse para tener dos dígitos un número entero)


numero_positivo = int(input("Ingrese un número: "))

if numero_positivo < 10:
    print("El número tiene un dígito")
else:
    print("El número tiene dos dígitos")     