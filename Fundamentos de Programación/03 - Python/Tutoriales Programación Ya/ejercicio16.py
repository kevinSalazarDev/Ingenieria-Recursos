# Se ingresa por teclado un valor entero, mostrar una leyenda que indique 
# si el número es positivo, negativo o nulo (es decir cero)

num1 = int(input("Ingrese un número: "))

if num1 > 0:
    print("El número es positivo")
else:
    if num1 < 0:
        print("El número es negativo")
    else:
        print("El número es nulo")




