print("Practico 2 - Estructuras condicionales")

# Actividad 1
print("\nEjercicio 1")
edad = int(input("Por favor, ingrese su edad en años: "))
if edad > 18:
    print("Es mayor de edad")

# Actividad 2
print("\nEjercicio 2")
nota = float(input("Por favor, ingrese su nota: "))
if nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")

# Actividad 3
print("\nEjercicio 3")
numero = int(input("Por favor, ingrese un número entero: "))
if numero % 2 == 0:
    print("Ha ingresado un número par")
else:
    print("Por favor, ingrese un número par")

# Actividad 4
print("\nEjercicio 4")
edad = int(input("Por favor, ingrese su edad en años: "))
if edad < 0:
    print("Por favor, ingrese un número positivo")
elif edad < 12:
    print("Niño/a")
elif edad < 18:
    print("Adolescente")
elif edad < 30:
    print("Adulto/a joven")
else:
    print("Adulto/a")

# Actividad 5
print("\nEjercicio 5")
contrasena = input("Por favor, ingrese su contraseña: ")
if 8 <= len(contrasena) <= 14:
    print("Ha ingresado una contraseña correcta")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")

# Actividad 6
print("\nEjercicio 6")
consumo = float(input("Ingrese su consumo mensual de energía eléctrica (en kWh): "))
if consumo < 150:
    print("Consumo bajo")
elif consumo <= 300:
    print("Consumo medio")
else:
    print("Consumo alto")
    if consumo > 500:
        print("Considere medidas de ahorro energético")

# Actividad 7
print("\nEjercicio 7")
frase = input("Por favor, ingrese una frase o palabra: ")
if len(frase) > 0 and frase[-1] in "AEIOUaeiou":
    print(f"{frase}!")
else:
    print(frase)

# Actividad 8
print("\nEjercicio 8")
nombre = input("Por favor, ingrese su nombre: ")
opcion = int(input("Ingrese 1 para mayúsculas, 2 para minúsculas o 3 para mayúscula inicial: "))
if opcion == 1:
    print(nombre.upper())
elif opcion == 2:
    print(nombre.lower())
elif opcion == 3:
    print(nombre.title())
else:
    print("Por favor, ingrese únicamente 1, 2 o 3")

# Actividad 9
print("\nEjercicio 9")
magnitud = float(input("Por favor, ingrese la magnitud del terremoto: "))
if magnitud < 3:
    print("Muy leve")
elif magnitud < 4:
    print("Leve")
elif magnitud < 5:
    print("Moderado")
elif magnitud < 6:
    print("Fuerte")
elif magnitud < 7:
    print("Muy Fuerte")
else:
    print("Extremo")

# Actividad 10
print("\nEjercicio 10")
hemisferio = input("Por favor, ingrese el hemisferio (N/S): ").lower()
mes = int(input("Por favor, ingrese el mes del año en números: "))
dia = int(input("Por favor, ingrese el día del mes en números: "))

if hemisferio == "n":
    if (mes == 12 and dia >= 21) or (mes in (1, 2)) or (mes == 3 and dia <= 20):
        print("Invierno")
    elif (mes == 3 and dia >= 21) or (mes in (4, 5)) or (mes == 6 and dia <= 20):
        print("Primavera")
    elif (mes == 6 and dia >= 21) or (mes in (7, 8)) or (mes == 9 and dia <= 20):
        print("Verano")
    elif (mes == 9 and dia >= 21) or (mes in (10, 11)) or (mes == 12 and dia <= 20):
        print("Otoño")
elif hemisferio == "s":
    if (mes == 12 and dia >= 21) or (mes in (1, 2)) or (mes == 3 and dia <= 20):
        print("Verano")
    elif (mes == 3 and dia >= 21) or (mes in (4, 5)) or (mes == 6 and dia <= 20):
        print("Otoño")
    elif (mes == 6 and dia >= 21) or (mes in (7, 8)) or (mes == 9 and dia <= 20):
        print("Invierno")
    elif (mes == 9 and dia >= 21) or (mes in (10, 11)) or (mes == 12 and dia <= 20):
        print("Primavera")
else:
    print("Por favor, ingrese N o S")
