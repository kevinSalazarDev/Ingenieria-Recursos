# Escribir un programa en el cual: dada una lista de tres valores numéricos 
# distintos se calcule e informe su rango de variación (debe mostrar el mayor y el menor de ellos)

numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))
numero3 = int(input("Ingrese el tercer número: "))

if numero1 < numero2 and numero1 < numero3:
    print(numero1)
else:
    if numero2 < numero3:
        print(numero2)
    else:
        print(numero3)    

if numero1 > numero2 and numero1 > numero3:
    print(numero1)
else:
    if numero2 > numero3:
        print(numero2)
    else:
        print(numero3)    
