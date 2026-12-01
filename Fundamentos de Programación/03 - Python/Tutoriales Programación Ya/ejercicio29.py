# Codificar un programa que solicite la carga de un valor positivo 
# y nos muestre desde 1 hasta el valor ingresado de uno en uno.
# Ejemplo: Si ingresamos 30 se debe mostrar en pantalla los números del 1 al 30.

numero1 = int(input("Ingrese un número: "))

contador = 1

while contador <= numero1:
    print(contador)
    contador = contador + 1
