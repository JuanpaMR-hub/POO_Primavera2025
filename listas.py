#1. Imprimir "Hola Mundo" con el uso de index de la lista
#2. Agregar el numero 5
#3. Eliminar las palabras "Hola" y "Mundo"
# Imprima la lista por cada paso que haga
#-----------------------------------------------------------
import os
os.system('cls')

lista = [1,2,"Hola",3,"Mundo",4]
#Acceder
print(lista[2],lista[4])

#Agregar
lista.append(5)
print(lista)

#Remover
lista.remove("Hola")
print(lista)
eliminada = lista.pop(3)
print(lista)
print(eliminada)

