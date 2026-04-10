usuario_correcto = "alumno"
clave_correcta = "python123"

acceso = False
intentos = 3

for intento in range(1, intentos + 1):
    usuario = input(f"Intento {intento}/{intentos} - Usuario: ")
    clave = input("Clave: ")
    
    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
        break
    else:
        print("Error: credenciales invalidas.")

if not acceso:
    print("Cuenta bloqueada")
else:
    continuar = True
    while continuar:
        print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        opcion = input("Opcion: ")
        
        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
            print("Error: opcion invalida.")
            continue
        
        opcion = int(opcion)
        if opcion == 1:
            print("Inscripto")
        elif opcion == 2:
            nueva_clave = input("Nueva clave: ")
            while len(nueva_clave) < 6:
                print("Error: minimo 6 caracteres.")
                nueva_clave = input("Nueva clave: ")

            confirmacion = input("Confirmar clave: ")
            while confirmacion != nueva_clave:
                print("Error: las claves no coinciden.")
                confirmacion = input("Confirmar clave: ")

            print("Clave actualizada correctamente.")
        elif opcion == 3:
            print("Segui adelante, lo estás haciendo muy bien.")
        else:
            continuar = False
            