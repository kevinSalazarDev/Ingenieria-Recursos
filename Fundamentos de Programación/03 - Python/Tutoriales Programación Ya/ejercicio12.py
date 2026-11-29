# Se ingresan tres notas de un alumno, si el promedio es mayor o igual 
# a siete mostrar un mensaje "Promocionado".


nota_1 = int(input("Ingrese su primera nota: "))
nota_2 = int(input("Ingrese su segunda nota: "))
nota_3 = int(input("Ingrese su tercera nota: "))

promedio = (nota_1+nota_2+nota_3)/3

if promedio >= 7:
    print("Aprobado")