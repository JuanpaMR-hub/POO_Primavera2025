# 2. Funciones
#     1. Crea una función llamada suma que tome de parámetros 2 números
#         1. Devuelve su suma e imprímela en un mensaje
#     2. Crea una función que determine si el numero es positivo, negativo o 0
#         1. Que imprima mensajes en cada escenario
#         2. Revisa cada escenario
#------------------------------------------------------------------------
import os
os.system('cls')

#1.--------------------------------
def suma(num1, num2) -> str:
    return num1 + num2

#print("El resultado de la suma es: ",suma(1,2))

#2.--------------------------------

def determina(numero:int)->None:
    if numero > 0:
        print("Es positivo")
    elif numero < 0:
        print("Es negativo")
    else:
        print("Es 0")
        
determina(0)

#BREAK HASTA 10:25