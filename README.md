# Evaluacion-en-Contacto-con-el-Docente-ANGEL-SERRANO
<div align="center">

# Software de Piedra, Papel o Tijera


[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![UIDE](https://img.shields.io/badge/UIDE-Ingeniería_en_Software-8B1E3F?style=for-the-badge)](#)
[![Asignatura](https://img.shields.io/badge/Materia-Lógica_de_Programación-E0A800?style=for-the-badge)](#)

</div>

---

## Datos Académicos del Proyecto

| Campo | Detalle |
| :--- | :--- |
| **Institución** | Universidad Internacional del Ecuador (UIDE) — *Powered by Arizona State University®* |
| **Actividad** | Evaluación en Contacto con el Docente |
| **Estudiante** | Serrano Sanmartin Angel Sebastian |
| **Carrera** | Ingeniería en Software |
| **Materia** | Lógica de Programación |
| **Docente** | Salazar Tapia Mónica Patricia |
| **Fecha** | 12 de diciembre de 2026 |

---

## Introducción

El uso prolongado de computadoras y dispositivos digitales forma parte cotidiana del estudio y el trabajo moderno, pero también favorece el sedentarismo digital y el desgaste mental cuando no se intercalan pausas breves. Este proyecto aborda esa necesidad mediante el desarrollo de un programa interactivo de **«Piedra, Papel o Tijera»** en Python, concebido como una pausa activa rápida, accesible y de bajo costo cognitivo.

A partir de un enfoque estructurado de resolución de problemas que abarca el análisis de causas y consecuencias, la comparación de alternativas, la selección justificada de una solución, su diseño por etapas y la definición de pruebas, se construyó una aplicación ligera de consola. El objetivo es ofrecer un descanso breve de **entre uno y tres minutos** que ayude a despejar la mente sin desviar al usuario de sus responsabilidades.

---

## Descripción del Problema

Estudiantes y trabajadores suelen encadenar horas continuas frente a una pantalla sin detenerse a realizar pausas activas. Este hábito responde a la monotonía de las jornadas extensas y a la falta de dinámicas rápidas y sencillas que permitan desconectarse por un par de minutos sin fricciones ni configuraciones complejas.
Entre las consecuencias más frecuentes se encuentran la fatiga visual, la tensión muscular, el aumento del estrés, la pérdida de concentración y el agotamiento cognitivo, factores que reducen el rendimiento académico o laboral. Frente a opciones como rutinas extensas de estiramiento o meditación, videojuegos complejos que incentivan la procrastinación o simples alarmas sin actividad asociada, se requiere una herramienta inmediata, de duración controlada y de reglas conocidas que facilite un breve respiro mental y permita retomar las tareas con mayor enfoque.


---

## Relación con los Contenidos de la Asignatura

* **Tipos de datos y variables:** Uso de enteros (`int`) para contadores de puntaje, empates y jugadas codificadas; cadenas de texto (`str`) para capturar la entrada del usuario y mostrar mensajes; y valores booleanos (`bool`) para evaluar condiciones de victoria.
* **Estructuras de control condicional:** Empleo de `if`, `elif` y `else` para validar entradas, mapear opciones numéricas a nombres legibles y determinar el resultado de cada ronda según las reglas del juego.
* **Estructuras repetitivas (bucles):** Uso de un bucle `while True` controlado con `break` y `continue` para gestionar las rondas y validar datos sin interrumpir el flujo, junto con un bucle `for` con `range(3, 0, -1)` para la cuenta regresiva.
* **Aleatoriedad y entrada/salida:** Integración del módulo estándar `random` (`random.randint`) para simular la elección de la computadora y funciones `input()` y `print()` para la interacción en consola.
* **Metodología de resolución y pruebas:** Aplicación de un ciclo de análisis, diseño modular, pruebas funcionales (caja negra), validación de entradas erróneas y revisión de usabilidad.

---
## CÓDIGO
1.	Inicialización y bucle principal: Se importan las librerías necesarias (random), se inicializan en cero los acumuladores (puntos_jugador, puntos_computadora y empates) y se abre un ciclo while True que representa cada ronda. En cada iteración se muestran el marcador actual y el menú (1 = Piedra, 2 = Papel, 3 = Tijera, 0 = Salir).
2.	Validación, jugada y resolución de la ronda: Se lee la entrada con input(). Si el usuario ingresa "0", break finaliza el bucle; si la cadena no corresponde a "1", "2" ni "3", se informa el error y continue repite la solicitud. Con una opción válida, se convierte a entero, se genera la jugada aleatoria de la computadora entre 1 y 3, se ejecuta la cuenta regresiva de 3 a 1 y se traducen ambos valores a texto. Mediante la variable booleana jugador_gana y comparaciones condicionales se evalúa si hay empate o qué bando suma un punto.
3.	Cierre y resumen de partida: Al salir del bucle, fuera de la sangría del while, se calcula el total de rondas (puntos_jugador + puntos_computadora + empates), se imprime el desglose de victorias, derrotas y empates, y se muestra un mensaje final según el resultado general.


---
## Reflexión sobre el Impacto de la Tecnología
La tecnología suele asociarse con el aumento de la productividad, pero su uso continuo y sin pausas puede amplificar el cansancio mental y el sedentarismo. Diseñar software pequeño y enfocado demuestra que la tecnología también puede emplearse para fomentar el autocuidado digital sin añadir complejidad ni distracciones excesivas.

En el ámbito educativo y laboral, herramientas ligeras y locales ofrecen ventajas prácticas: funcionan sin conexión, responden al instante y respetan el tiempo disponible del usuario. Sin embargo, su impacto positivo depende de cómo se integren en los hábitos diarios: una pausa breve puede renovar la atención, mientras que el uso sin límites puede convertir cualquier dinámica en una distracción prolongada. Utilizar el desarrollo de software con un propósito consciente permite equilibrar eficiencia, bienestar y criterio crítico frente a las herramientas digitales
