# Realizar la carga del precio de un producto y la cantidad a llevar. 
# Mostrar cuanto se debe pagar (se ingresa un valor entero en el precio del producto)


precio=int(input("Ingrese el precio del producto: "))
cantidad=int(input("Ingrese la cantidad de productos: "))
total=precio*cantidad
print("El precio total es: ")
print(total)