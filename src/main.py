
# =====================================================
# PROYECTO: JUEGO DEL AHORCADO
# Lenguaje: Python
# PASO 2: DESARROLLO DEL PROGRAMA
# =====================================================

import random

# -----------------------------------------------------
# 1. PALABRAS ORGANIZADAS POR DIFICULTAD
# -----------------------------------------------------

PALABRAS = {
    "FACIL": [
        "CASA",
        "GATO",
        "PERRO",
        "MESA",
        "LIBRO",
        "FLOR",
        "LUNA",
        "SOL"
    ],

    "MEDIA": [
        "COMPUTADORA",
        "TECLADO",
        "INTERNET",
        "SOFTWARE",
        "PROCESADOR",
        "UNIVERSIDAD",
        "PYTHON"
    ],

    "DIFICIL": [
        "PROGRAMACION",
        "ALGORITMO",
        "DESARROLLO",
        "ARQUITECTURA",
        "CIBERSEGURIDAD",
        "PROGRAMADOR",
        "INFORMACION"
    ]
}

# Cantidad de intentos según la dificultad
INTENTOS_DIFICULTAD = {
    "FACIL": 8,
    "MEDIA": 6,
    "DIFICIL": 4
}


# -----------------------------------------------------
# 2. ETAPAS DEL DIBUJO DEL AHORCADO
# -----------------------------------------------------

AHORCADO = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """
]


# -----------------------------------------------------
# 3. FUNCIONES DEL JUEGO
# -----------------------------------------------------

def seleccionar_palabra(dificultad):
    """Selecciona una palabra aleatoria según la dificultad."""
    return random.choice(PALABRAS[dificultad])


def mostrar_palabra_oculta(palabra, letras_adivinadas):
    """Muestra las letras descubiertas y oculta las demás."""

    resultado = ""

    for letra in palabra:
        if letra in letras_adivinadas:
            resultado += letra + " "
        else:
            resultado += "_ "

    return resultado


def validar_entrada(letra):
    """Comprueba que el jugador ingrese una sola letra."""

    return len(letra) == 1 and letra.isalpha()


def mostrar_ahorcado(errores, max_intentos):
    """Muestra el dibujo según los errores cometidos."""

    etapa = (errores * 6) // max_intentos

    print(AHORCADO[etapa])


# -----------------------------------------------------
# 4. SELECCIONAR NIVEL DE DIFICULTAD
# -----------------------------------------------------

def seleccionar_dificultad():

    while True:

        print("\n================================")
        print("       NIVEL DE DIFICULTAD")
        print("================================")
        print("1. Fácil   - 8 intentos")
        print("2. Medio   - 6 intentos")
        print("3. Difícil - 4 intentos")
        print("4. Regresar al menú")

        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "1":
            return "FACIL"

        elif opcion == "2":
            return "MEDIA"

        elif opcion == "3":
            return "DIFICIL"

        elif opcion == "4":
            return None

        else:
            print("\nOpción inválida. Intenta nuevamente.")


# -----------------------------------------------------
# 5. INSTRUCCIONES DEL JUEGO
# -----------------------------------------------------

def mostrar_instrucciones():

    print("\n================================")
    print("       INSTRUCCIONES")
    print("================================")

    print("1. El sistema selecciona una palabra secreta.")
    print("2. Debes descubrirla ingresando una letra.")
    print("3. Cada letra correcta se muestra en pantalla.")
    print("4. Cada error reduce tus intentos.")
    print("5. No puedes repetir letras.")
    print("6. Ganas si descubres toda la palabra.")
    print("7. Pierdes si se terminan tus intentos.")

    print("\nNIVELES DE DIFICULTAD:")
    print("Fácil: 8 intentos.")
    print("Medio: 6 intentos.")
    print("Difícil: 4 intentos.")

    input("\nPresiona ENTER para regresar al menú...")


# -----------------------------------------------------
# 6. INICIAR UNA PARTIDA
# -----------------------------------------------------

def iniciar_juego(dificultad):

    palabra = seleccionar_palabra(dificultad)

    letras_adivinadas = []

    max_intentos = INTENTOS_DIFICULTAD[dificultad]

    intentos = max_intentos

    print("\n================================")
    print("       JUEGO DEL AHORCADO")
    print("================================")

    print("Dificultad:", dificultad)
    print("Tienes", intentos, "intentos para descubrir la palabra.")

    # Ciclo principal de la partida
    while intentos > 0:

        errores = max_intentos - intentos

        mostrar_ahorcado(errores, max_intentos)

        print("Palabra:",
              mostrar_palabra_oculta(palabra, letras_adivinadas))

        print("Intentos restantes:", intentos)

        print("Letras utilizadas:",
              ", ".join(letras_adivinadas)
              if letras_adivinadas else "Ninguna")

        # Comprobar si el jugador descubrió la palabra
        if all(letra in letras_adivinadas for letra in palabra):
            break

        # Solicitar una letra
        letra = input("\nIngresa una letra: ").strip().upper()

        # Validar la entrada
        if not validar_entrada(letra):

            print("Error: ingresa una sola letra válida.")
            continue

        # Evitar letras repetidas
        if letra in letras_adivinadas:

            print("Ya utilizaste esa letra. Prueba con otra.")
            continue

        # Guardar la letra ingresada
        letras_adivinadas.append(letra)

        # Comprobar si la letra pertenece a la palabra
        if letra in palabra:

            print("\n¡Correcto! La letra pertenece a la palabra.")

        else:

            intentos -= 1

            print("\nIncorrecto. Has perdido un intento.")

    # Mostrar el resultado final
    print("\n================================")

    if all(letra in letras_adivinadas for letra in palabra):

        print("¡FELICIDADES! ¡HAS GANADO!")
        print("Descubriste la palabra:", palabra)

    else:

        mostrar_ahorcado(6, 6)

        print("¡HAS PERDIDO!")
        print("La palabra secreta era:", palabra)

    print("================================")


# -----------------------------------------------------
# 7. MENÚ DESPUÉS DE CADA PARTIDA
# -----------------------------------------------------

def menu_final_partida():

    while True:

        print("\n================================")
        print("       FIN DE LA PARTIDA")
        print("================================")

        print("1. Jugar otra partida")
        print("2. Volver al menú principal")
        print("3. Salir del juego")

        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "1":
            return "REPETIR"

        elif opcion == "2":
            return "MENU"

        elif opcion == "3":
            return "SALIR"

        else:
            print("\nOpción inválida. Selecciona 1, 2 o 3.")


# -----------------------------------------------------
# 8. MENÚ PRINCIPAL
# -----------------------------------------------------

def mostrar_menu():

    print("\n================================")
    print("       JUEGO DEL AHORCADO")
    print("================================")

    print("1. Iniciar partida")
    print("2. Instrucciones")
    print("3. Salir")

    print("================================")


# -----------------------------------------------------
# 9. FUNCIÓN PRINCIPAL DEL PROGRAMA
# -----------------------------------------------------

def iniciar_programa():

    while True:

        mostrar_menu()

        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "1":

            dificultad = seleccionar_dificultad()

            if dificultad is not None:

                # Permite jugar varias partidas consecutivas
                while True:

                    iniciar_juego(dificultad)

                    decision = menu_final_partida()

                    if decision == "REPETIR":
                        continue

                    elif decision == "MENU":
                        break

                    elif decision == "SALIR":
                        print("\nGracias por jugar.")
                        print("¡Hasta pronto!")
                        return

        elif opcion == "2":

            mostrar_instrucciones()

        elif opcion == "3":

            print("\nGracias por jugar.")
            print("¡Hasta pronto!")
            break

        else:

            print("\nOpción inválida. Selecciona 1, 2 o 3.")


# -----------------------------------------------------
# 10. EJECUTAR EL PROGRAMA
# -----------------------------------------------------

if __name__ == "__main__":
    iniciar_programa()
