
#  Falta por hacer:
#    [ ] Decidir quién gana cada ronda
#    [ ] Actualizar el marcador
#    [ ] Mostrar el resultado final

import random  # Importa módulo para números aleatorios

rondas_totales = 5  # Define total de rondas
puntos_jugador = 0  # Inicia puntaje del jugador
puntos_computadora = 0  # Inicia puntaje de computadora
empates = 0  # Inicia contador de empates

print("     PIEDRA, PAPEL O TIJERA")  # Muestra título del juego
print("Se jugarán", rondas_totales, "rondas. Escribe 0 en cualquier momento para salir.")  # Muestra reglas iniciales

for ronda in range(1, rondas_totales + 1):  # Itera cada ronda de 1 a 5

    print("\n------------------------------------")  # Imprime separador visual
    print("RONDA", ronda, "de", rondas_totales)  # Muestra número de ronda actual
    print("Marcador -> Tú:", puntos_jugador, "| Computadora:", puntos_computadora, "| Empates:", empates)  # Muestra marcador actual
    print("1 = Piedra   2 = Papel   3 = Tijera   0 = Salir")  # Muestra menú de opciones

    eleccion = input("Elige tu jugada: ")  # Lee entrada del usuario

    if eleccion == "0":  # Comprueba si el usuario eligió salir
        print("Saliendo del juego...")  # Informa salida del juego
        break  # Termina el bucle de rondas

    if eleccion != "1" and eleccion != "2" and eleccion != "3":  # Valida que la entrada sea 1, 2 o 3
        print("Opción no válida. Escribe 1, 2, 3 o 0. Esta ronda se cancela.")  # Avisa entrada inválida
        continue  # Salta al siguiente ciclo sin contar ronda

    jugador = int(eleccion)  # Convierte elección a entero
    computadora = random.randint(1, 3)  # Genera jugada aleatoria de computadora (1-3)

    print("\n¡Piedra, papel o tijera!")  # Anuncia cuenta regresiva
    for numero in range(3, 0, -1):  # Cuenta regresiva de 3 a 1
        print(numero, "...")  # Imprime número de cuenta regresiva
    print("¡YA!")  # Indica inicio de la jugada

    if jugador == 1:  # Si eligió 1
        nombre_jugador = "Piedra"  # Asigna nombre Piedra
    elif jugador == 2:  # Si eligió 2
        nombre_jugador = "Papel"  # Asigna nombre Papel
    else:  # Si eligió 3
        nombre_jugador = "Tijera"  # Asigna nombre Tijera

    if computadora == 1:  # Si computadora sacó 1
        nombre_computadora = "Piedra"  # Asigna nombre Piedra
    elif computadora == 2:  # Si computadora sacó 2
        nombre_computadora = "Papel"  # Asigna nombre Papel
    else:  # Si computadora sacó 3
        nombre_computadora = "Tijera"  # Asigna nombre Tijera

    print("Tú elegiste:", nombre_jugador)  # Muestra jugada del jugador
    print("La computadora eligió:", nombre_computadora)  # Muestra jugada de la computadora



















































    # PENDIENTE: decidir quién gana la ronda
    #     - Comparar "jugador" con "computadora" usando if / elif / else.
    #     - Mostrar si hubo empate, si ganas tú o si gana la computadora.
    #     - Actualizar el marcador: puntos_jugador, puntos_computadora y empates.































