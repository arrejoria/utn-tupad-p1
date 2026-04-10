
nombre_cliente = input("Ingrese el nombre del cliente: ")
while not nombre_cliente.isalpha():
    print("Error: ingrese solo letras.")
    nombre_cliente = input("Ingrese el nombre del cliente: ")
    
    
cantidad_comprada = input("Ingrese la cantidad comprada: ")
while not cantidad_comprada.isdigit() or int(cantidad_comprada) <= 0:
    print("Error: ingrese un numero valido.")
    cantidad_comprada = input("Ingrese la cantidad comprada: ")
    
cantidad_comprada = int(cantidad_comprada)
total_sin_descuento = 0
total_con_descuento = 0.0

for i in range(1, cantidad_comprada + 1):
    precio_producto = input(f"Ingrese el precio del producto {i}: ")
    while not precio_producto.isdigit():
        print("Error: ingrese un precio valido.")
        precio_producto = input(f"Ingrese el precio del producto {i}: ")
        
    precio_producto = int(precio_producto)
    
    descuento_producto = input(f"¿El producto {i} tiene descuento? (S/N): ").lower()
    
    while descuento_producto != "s" and descuento_producto != "n":
        print("Error: ingrese S o N.")
        descuento_producto = input(f"¿El producto {i} tiene descuento? (S/N): ").lower()
    
    if descuento_producto == "s":
        precio_con_descuento = precio_producto * 0.9
    else:
        precio_con_descuento = precio_producto
        
    total_con_descuento += precio_con_descuento
    total_sin_descuento += precio_producto      

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad_comprada

print(f"Cliente: {nombre_cliente}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")