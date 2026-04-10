operador = input("Nombre del operador: ")
while not operador.isalpha():
    print("Error: solo se permiten letras.")
    operador = input("Nombre del operador: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

seguir = True
while seguir:
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del dia")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    opcion = input("Opcion: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        if not opcion.isdigit():
            print("Error: ingrese un numero valido.")
        else:
            print("Error: opcion fuera de rango.")
        opcion = input("Opcion: ")
    opcion = int(opcion)

    if opcion == 1:
        dia = input("Dia (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            if not dia.isdigit():
                print("Error: ingrese un numero valido.")
            else:
                print("Error: opcion fuera de rango.")
            dia = input("Dia (1=Lunes, 2=Martes): ")
        dia = int(dia)

        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            print("Error: solo se permiten letras.")
            paciente = input("Nombre del paciente: ")

        if (dia == 1 and (paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4)) or (dia == 2 and (paciente == martes1 or paciente == martes2 or paciente == martes3)):
            print("Error: el paciente ya tiene un turno ese dia.")
        elif dia == 1:
            if lunes1 == "":
                lunes1 = paciente
            elif lunes2 == "":
                lunes2 = paciente
            elif lunes3 == "":
                lunes3 = paciente
            elif lunes4 == "":
                lunes4 = paciente
            else:
                print("No quedan turnos disponibles para Lunes.")
        else:
            if martes1 == "":
                martes1 = paciente
            elif martes2 == "":
                martes2 = paciente
            elif martes3 == "":
                martes3 = paciente
            else:
                print("No quedan turnos disponibles para Martes.")

    elif opcion == 2:
        dia = input("Dia (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            if not dia.isdigit():
                print("Error: ingrese un numero valido.")
            else:
                print("Error: opcion fuera de rango.")
            dia = input("Dia (1=Lunes, 2=Martes): ")
        dia = int(dia)

        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            print("Error: solo se permiten letras.")
            paciente = input("Nombre del paciente: ")

        if dia == 1:
            if paciente == lunes1:
                lunes1 = ""
                print("Turno cancelado.")
            elif paciente == lunes2:
                lunes2 = ""
                print("Turno cancelado.")
            elif paciente == lunes3:
                lunes3 = ""
                print("Turno cancelado.")
            elif paciente == lunes4:
                lunes4 = ""
                print("Turno cancelado.")
            else:
                print("Error: no se encontro ese turno.")
        else:
            if paciente == martes1:
                martes1 = ""
                print("Turno cancelado.")
            elif paciente == martes2:
                martes2 = ""
                print("Turno cancelado.")
            elif paciente == martes3:
                martes3 = ""
                print("Turno cancelado.")
            else:
                print("Error: no se encontro ese turno.")

    elif opcion == 3:
        dia = input("Dia (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            if not dia.isdigit():
                print("Error: ingrese un numero valido.")
            else:
                print("Error: opcion fuera de rango.")
            dia = input("Dia (1=Lunes, 2=Martes): ")
        dia = int(dia)

        if dia == 1:
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        else:
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    elif opcion == 4:
        ocupados_lunes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        ocupados_martes = 0
        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        print(f"Lunes: ocupados {ocupados_lunes}, disponibles {4 - ocupados_lunes}")
        print(f"Martes: ocupados {ocupados_martes}, disponibles {3 - ocupados_martes}")
        if ocupados_lunes > ocupados_martes:
            print("Dia con mas turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Dia con mas turnos: Martes")
        else:
            print("Dia con mas turnos: Empate")

    else:
        seguir = False
