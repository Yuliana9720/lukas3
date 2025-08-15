#----------------------------------------
"""
Actividad 1: Número positivo, negativo o cero. Solicite al usuario un número entero y muestre en pantalla si el número es positivo,
negativo o cero.
"""

numero = int(input("actividad 1 - ingrese un numero entero: "))

if numero > 0:
    print("El numero es positivo")
elif numero < 0:
    print ("El numero es negativo")
else:
    print ("El numero es cero")

 #----------------------------------------
"""
 Actividad 2: Número par o impar. Pida al usuario un
número entero y determine si es par o impar.
"""
numero = int(input("actividad 2 - ingrese otro numero entero: "))

if numero % 2 == 0:
    print("El numero es par")
else:
    print("El numero es impar")

 #----------------------------------------
"""
 Actividad 3: Evaluación de notas. Reciba una nota
(entre 0 y 5) e indique el desempeño del estudiante según las siguientes
condiciones:
Excelente: 4.5 a 5
Aprobado: 3.0 a 4.4
Reprobado: menor a 3.0
"""
nota = float(input("actividad 3 - ingrese una nota entre 0 y 5: "))

if nota > 4.5 and nota <= 5:
    print("Exelente")
elif nota >= 3.0 and nota <= 4.4:
    print("Aprobado")  
elif nota >= 0 and nota < 3.0:
    print("Reprobado")
else:
 print("Nota invalida")

#----------------------------------------
"""
 Actividad 4: Clasificación por edad. Pida la edad y clasifique a una
persona según su edad:
Menor de 12 años: Niño
Entre 13 y 17 años: Adolescente
Entre 18 y 59 años: Adulto
60 años o más: Adulto mayor
"""
edad = int(input("actividad 4 - ingrese su edad: "))

if edad < 12:
    print("Niño")
elif edad >= 13 and edad <= 17:
    print("Adolecente")
elif edad >= 18 and edad <= 59:
    print("Adulto")
elif edad >= 60:
    print("Adulto mayor")
else:
    print("edad invalida")

#----------------------------------------
"""
Actividad 5: Tarifas de transporte. El programa debe solicitar la edad del usuario y aplicar las siguientes condiciones:
Menores de 5 años: Pasan gratis.
Entre 5 y 12 años: Pagan tarifa infantil: $2.000.
Entre 13 y 59 años: Pagan tarifa plena: $3.500.
A partir de 60 años: Pagan
 tarifa reducida: $2.500.
"""
edad = int(input("actividad 5 - ingrese su edad para las tarifas de transporte: "))

if edad <= 5:
    print("Pasan gratis")
elif edad >= 6 and edad <= 12:
    print("Pagan tarifa infantil: $2.000.")
elif edad >= 13 and edad <= 59:
    print("Pagan tarifa plena: $3.500.")
elif edad >= 60:
    print("Pagan tarifa reducida: $2.500.")
else:
    print("edad invalida")