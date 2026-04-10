import math

print("Practico 1 - Estructuras secuenciales")

# Ejercicio 1
print("\nEjercicio 1")
print("Hola Mundo!")

# Ejercicio 2
print("\nEjercicio 2")
nombre = input("Ingrese su nombre: ")
print(f"Hola {nombre}!")

# Ejercicio 3
print("\nEjercicio 3")
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = input("Ingrese su edad: ")
residencia = input("Ingrese su lugar de residencia: ")
print(f"Soy {nombre} {apellido}, tengo {edad} anos y vivo en {residencia}.")

# Ejercicio 4
print("\nEjercicio 4")
radio = float(input("Ingrese el radio del circulo: "))
area = math.pi * radio ** 2
perimetro = 2 * math.pi * radio
print(f"Area: {area:.2f}")
print(f"Perimetro: {perimetro:.2f}")

# Ejercicio 5
print("\nEjercicio 5")
segundos = float(input("Ingrese una cantidad de segundos: "))
horas = segundos / 3600
print(f"{segundos} segundos equivalen a {horas:.2f} horas")

# Ejercicio 6
print("\nEjercicio 6")
numero = int(input("Ingrese un numero: "))
print(f"{numero} x 1 = {numero * 1}")
print(f"{numero} x 2 = {numero * 2}")
print(f"{numero} x 3 = {numero * 3}")
print(f"{numero} x 4 = {numero * 4}")
print(f"{numero} x 5 = {numero * 5}")
print(f"{numero} x 6 = {numero * 6}")
print(f"{numero} x 7 = {numero * 7}")
print(f"{numero} x 8 = {numero * 8}")
print(f"{numero} x 9 = {numero * 9}")
print(f"{numero} x 10 = {numero * 10}")

# Ejercicio 7
print("\nEjercicio 7")
numero_1 = float(input("Ingrese el primer numero distinto de 0: "))
numero_2 = float(input("Ingrese el segundo numero distinto de 0: "))
suma = numero_1 + numero_2
division = numero_1 / numero_2
multiplicacion = numero_1 * numero_2
resta = numero_1 - numero_2
print(f"Suma: {suma}")
print(f"Division: {division:.2f}")
print(f"Multiplicacion: {multiplicacion}")
print(f"Resta: {resta}")

# Ejercicio 8
print("\nEjercicio 8")
altura = float(input("Ingrese su altura en metros: "))
peso = float(input("Ingrese su peso en kilogramos: "))
imc = peso / (altura ** 2)
print(f"Su indice de masa corporal es: {imc:.2f}")

# Ejercicio 9
print("\nEjercicio 9")
celsius = float(input("Ingrese la temperatura en grados Celsius: "))
fahrenheit = (9 / 5) * celsius + 32
print(f"La temperatura equivalente en Fahrenheit es: {fahrenheit:.2f}")

# Ejercicio 10
print("\nEjercicio 10")
numero_1 = float(input("Ingrese el primer numero: "))
numero_2 = float(input("Ingrese el segundo numero: "))
numero_3 = float(input("Ingrese el tercer numero: "))
promedio = (numero_1 + numero_2 + numero_3) / 3
print(f"El promedio es: {promedio:.2f}")
