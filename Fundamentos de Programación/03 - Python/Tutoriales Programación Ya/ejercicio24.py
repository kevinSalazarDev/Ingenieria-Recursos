# Se ingresan tres valores por teclado, si todos son iguales se imprime 
# la suma del primero con el segundo y a este resultado se lo multiplica por el tercero.


numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))
numero3 = int(input("Ingrese el tercer número: "))

if numero1 == numero2 and numero2 == numero3:
    suma = numero1 + numero2
    print(suma)
    multiplicacion = suma * numero3
    print(multiplicacion)