import os
os.system('cls')


class Producto:
    def __init__(self,id:int,nombre:str,precio:float,stock:int):
        self._id = id
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        
    def cambiar_precio(self,nuevo_precio:float):
        self.precio = nuevo_precio
        
    def __str__(self):
        return (f"Producto : {self.nombre}")
        
p1 = Producto(1,"Producto 1",10,1)
p2 = Producto(2,"Producto 2",20,10)
p3 = Producto(3,"Producto 3",30,100)

inventario = [p1,p2,p3]

precio_total = 0
for producto in inventario:
    print(producto.nombre)
    print(producto.precio)
    print("------------------------")
    precio_total += producto.precio * producto.stock
    
print("El valor total del inventario es: ",precio_total)