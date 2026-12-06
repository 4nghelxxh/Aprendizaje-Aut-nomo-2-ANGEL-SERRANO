
#  Falta por hacer:
#    [ ] Decidir quién gana cada ronda
#    [ ] Actualizar el marcador
#    [ ] Mostrar el resultado final

import random



rondas_totales = 5         
puntos_jugador = 0         
puntos_computadora = 0     
empates = 0                

print("     PIEDRA, PAPEL O TIJERA")
print("Se jugarán", rondas_totales, "rondas. Escribe 0 en cualquier momento para salir.")


for ronda in range(1, rondas_totales + 1):

   
    print("\n------------------------------------")   
    print("RONDA", ronda, "de", rondas_totales)
    print("Marcador -> Tú:", puntos_jugador, "| Computadora:", puntos_computadora, "| Empates:", empates)
    print("1 = Piedra   2 = Papel   3 = Tijera   0 = Salir")

    eleccion = input("Elige tu jugada: ")

    
    if eleccion == "0":
        print("Saliendo del juego...")
        break              


    if eleccion != "1" and eleccion != "2" and eleccion != "3":
        print("Opción no válida. Escribe 1, 2, 3 o 0. Esta ronda se cancela.")
        continue

    
    jugador = int(eleccion)               
    computadora = random.randint(1, 3)     

    print("\n¡Piedra, papel o tijera!")
    for numero in range(3, 0, -1):
        print(numero, "...")
    print("¡YA!")

    if jugador == 1:
        nombre_jugador = "Piedra"
    elif jugador == 2:
        nombre_jugador = "Papel"
    else:
        nombre_jugador = "Tijera"

    if computadora == 1:
        nombre_computadora = "Piedra"
    elif computadora == 2:
        nombre_computadora = "Papel"
    else:
        nombre_computadora = "Tijera"

    print("Tú elegiste:", nombre_jugador)
    print("La computadora eligió:", nombre_computadora)





















































    # PENDIENTE: decidir quién gana la ronda
    #     - Comparar "jugador" con "computadora" usando if / elif / else.
    #     - Mostrar si hubo empate, si ganas tú o si gana la computadora.
    #     - Actualizar el marcador: puntos_jugador, puntos_computadora y empates.































