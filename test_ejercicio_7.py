
import Ejercicio_7_repaso

producto_1= Ejercicio_7_repaso.Producto('PC',1200,10)
producto_2= Ejercicio_7_repaso.Producto('TV',700,12)
producto_3= Ejercicio_7_repaso.Producto('Impresora',70,15)
inventario=[producto_1,producto_2,producto_3]

print(producto_1.calculo())

for i in inventario:
    print(f'El producto {i.nombre}, tiene un valor en el inventario de {i.calculo()} Euros.')