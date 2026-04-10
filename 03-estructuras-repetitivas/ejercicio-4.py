agente = input("Nombre del agente: ")
while not agente.isalpha():
    print("Error: solo se permiten letras.")
    agente = input("Nombre del agente: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzadas_seguidas = 0
bloqueado = False

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueado:
    print(f"Agente: {agente} | Energia: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")
    opcion = input("Opcion: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        if not opcion.isdigit():
            print("Error: ingrese un numero valido.")
        else:
            print("Error: opcion fuera de rango.")
        opcion = input("Opcion: ")
    opcion = int(opcion)

    if opcion == 1:
        forzadas_seguidas += 1
        energia -= 20
        tiempo -= 2
        if forzadas_seguidas >= 3:
            alarma = True
            print("La cerradura se trabo y salto la alarma.")
        elif energia < 40:
            riesgo = input("Riesgo de alarma (1-3): ")
            while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                if not riesgo.isdigit():
                    print("Error: ingrese un numero valido.")
                else:
                    print("Error: opcion fuera de rango.")
                riesgo = input("Riesgo de alarma (1-3): ")
            riesgo = int(riesgo)
            if riesgo == 3:
                alarma = True
                print("Alarma activada.")
        if not alarma and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Cerradura abierta.")
    elif opcion == 2:
        forzadas_seguidas = 0
        energia -= 10
        tiempo -= 3
        print("Iniciando hackeo...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(f"Paso {paso}/4 - codigo parcial: {codigo_parcial}")
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Se abrio una cerradura por hackeo.")
    else:
        forzadas_seguidas = 0
        energia = min(100, energia + 15)
        tiempo -= 1
        if alarma:
            energia -= 10
        print("Descanso realizado.")

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado por alarma.")
        bloqueado = True
        break

if cerraduras_abiertas == 3:
    print("VICTORIA: abriste la boveda.")
elif bloqueado:
    print("DERROTA (bloqueo).")
else:
    print("DERROTA.")
