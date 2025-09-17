import os
os.system('cls')

class Persona:
    def __init__(self,nombre,apellido):
        self.nombre = nombre
        self.apellido = apellido
        
    def saludar(self):
        print("Holaaa",self.nombre)   
        self.nombre = "nueo nombre"
       
objeto1 = Persona("Pablo","Picasso")
objeto2 = Persona("Diego","De Paula")
objeto1.saludar() 
objeto2.saludar() 