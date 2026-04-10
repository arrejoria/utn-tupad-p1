nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado = 15
ataque_enemigo = 12

print("=== INICIO DEL COMBATE ===")
while vida_jugador > 0 and vida_enemigo > 0:
    print(f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("Elige accion:")
    print("1. Ataque Pesado!")
    print("2. Rafaga Veloz")
    print("3. Curar")
    opcion = input("Opcion: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        if not opcion.isdigit():
            print("Error: Ingrese un numero valido")
        else:
            print("Error: opcion fuera de rango.")
        opcion = input("Opcion: ")
    opcion = int(opcion)

    if opcion == 1:
        dano = ataque_pesado
        if vida_enemigo < 20:
            dano = ataque_pesado * 1.5
        vida_enemigo -= dano
        print(f"!Atacaste al enemigo por {dano} puntos de dano!")
    elif opcion == 2:
        print(">> !Inicias una rafaga de golpes!")
        for _ in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de dano")
    else:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te curaste 30 puntos de vida.")
        else:
            print("!No quedan pociones!")

    if vida_enemigo > 0:
        vida_jugador -= ataque_enemigo
        print("!El enemigo te ataco por 12 puntos de dano!")

if vida_jugador > 0:
    print(f"VICTORIAAA! {nombre} ha ganado la batalla")
else:
    print("DERROTA. Has caido en combate :(")
