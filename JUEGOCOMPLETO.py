
#  Cómo se juega:
#    - Escribes 1, 2 o 3 para elegir tu jugada (0 para salir).
#    - La computadora elige la suya al azar.
#    - Piedra vence a Tijera, Tijera vence a Papel y Papel vence a Piedra.

 
# "random" nos permite generar números al azar; lo usaremos para que
# la computadora elija su jugada sin que podamos adivinarla.
import random
 
 
puntos_jugador = 0         # int -> rondas ganadas por el jugador
puntos_computadora = 0     # int -> rondas ganadas por la computadora
empates = 0                # int -> rondas empatadas
 

print("     PIEDRA, PAPEL O TIJERA")

# 2. BUCLE PRINCIPAL (while)
# "while True" significa "repite esto para siempre".
# No es peligroso porque dentro usamos "break" para salir
# cuando el jugador escribe 0. Cada vuelta del bucle = una ronda.
while True:
 
    # 2.1 Mostramos el marcador y el menú de opciones
    print("Marcador-> Tú:", puntos_jugador, "| Computadora:", puntos_computadora, "| Empates:", empates)
    print("1 = Piedra   2 = Papel   3 = Tijera   0 = Salir")
 
    # 2.2 Leemos lo que escribe el jugador
    # input() muestra un mensaje y guarda lo que la persona escribe.
    # OJO: input() siempre guarda TEXTO (str), aunque escribas un número.
    eleccion = input("Elige tu jugada: ")
 
    # 2.3 Si escribe 0, salimos del bucle
    if eleccion == "0":
        print("Saliendo del juego...")
        break               # "break" termina el while de inmediato
 
    # 2.4 Validamos la opción
    # Como "eleccion" es texto, la comparamos con "1", "2" y "3" (entre comillas).
    # Si NO es "1" y NO es "2" y NO es "3", entonces no es una opción válida.
    if eleccion != "1" and eleccion != "2" and eleccion != "3":
        print("Opción no válida. Escribe 1, 2, 3 o 0.")
        continue            # "continue" vuelve al inicio del while sin jugar esta ronda
 
    # A partir de aquí estamos seguros de que eligió 1, 2 o 3.
 
    # 2.5 Guardamos las jugadas como números
    jugador = int(eleccion)                 # int() convierte el texto "2" en el número 2
    computadora = random.randint(1, 3)      # número al azar: 1, 2 o 3
 
    # 2.6 Cuenta regresiva con un bucle for
    # range(3, 0, -1) cuenta hacia atrás: 3, 2, 1 (se detiene antes del 0).
    print("\n¡Piedra, papel o tijera!")
    for numero in range(3, 0, -1):
        print(numero, "...")
    print("¡YA!")
 
    # 2.7 Convertimos los números en nombres para mostrarlos en pantalla
    # (1 = Piedra, 2 = Papel, 3 = Tijera)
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
 
    # 2.8 Decidimos quién gana la ronda
    # Primero averiguamos si el jugador gana. Usamos una variable bool
    # (True / False) que empieza en False y solo cambia a True
    # si se cumple alguna de las 3 combinaciones ganadoras.
    jugador_gana = False
    if jugador == 1 and computadora == 3:       # Piedra vence a Tijera
        jugador_gana = True
    elif jugador == 2 and computadora == 1:     # Papel vence a Piedra
        jugador_gana = True
    elif jugador == 3 and computadora == 2:     # Tijera vence a Papel
        jugador_gana = True
 
    # Ahora mostramos el resultado y actualizamos el marcador
    if jugador == computadora:
        print("¡Empate! Nadie suma puntos.")
        empates = empates + 1
    elif jugador_gana:
        print("¡Ganaste esta ronda!")
        puntos_jugador = puntos_jugador + 1
    else:
        print("La computadora gana esta ronda.")
        puntos_computadora = puntos_computadora + 1
 
 
# 3. RESULTADO FINAL
# Este código NO tiene sangría, por eso está fuera del while:
# solo se ejecuta cuando el bucle termina (cuando escribes 0).
total_rondas = puntos_jugador + puntos_computadora + empates
 

print("         RESULTADO FINAL")
print("Rondas jugadas:", total_rondas)
print("Tus victorias:", puntos_jugador)
print("Victorias de la computadora:", puntos_computadora)
print("Empates:", empates)
 
if total_rondas == 0:
    print("No jugaste ninguna ronda. ¡Vuelve pronto!")
elif puntos_jugador > puntos_computadora:
    print("¡Ganaste el juego, felicidades!")
elif puntos_jugador < puntos_computadora:
    print("La computadora ganó el juego. ¡Inténtalo de nuevo!")
else:
    print("El juego terminó empatado.")
 
print("¡Gracias por jugar!")
