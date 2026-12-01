# Desarrollar un programa que permita la carga de 10 valores por teclado 
# y nos muestre posteriormente la suma de los valores ingresados y su promedio.

contador = 1
suma = 0

while contador <= 10:
    valor = int(input("Ingrese un valor: "))
    suma = suma + valor
    contador = contador + 1

promedio = suma / 10

print("La suma es:")
print(suma)
print("El promedio es:")
print(promedio)
