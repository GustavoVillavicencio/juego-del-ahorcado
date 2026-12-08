# ==========================================
# PROYECTO: JUEGO DEL AHORCADO
# Lenguaje: Python
# Primer avance - Paso 1
# ==========================================

import random

# Lista inicial de palabras del juego
PALABRAS = [
    "COMPUTADORA",
    "PROGRAMACION",
    "TECLADO",
    "SOFTWARE",
    "UNIVERSIDAD"
]


def seleccionar_palabra():
    """Selecciona una palabra aleatoria."""
    return random.choice(PALABRAS)


def mostrar_palabra_oculta(palabra):
    """Muestra un guion bajo por cada letra."""
    return "_ " * len(palabra)


def validar_entrada(letra):
    """Comprueba que se ingrese una sola letra."""
    return len(letra) == 1 and letra.isalpha()


def iniciar_avance():
    """Inicia la primera etapa del juego."""

    print("=" * 40)
    print("       JUEGO DEL AHORCADO")
    print("=" * 40)

    # Seleccionar palabra secreta
    palabra = seleccionar_palabra()

    print("\nBienvenido al juego.")
    print("Debes descubrir la palabra secreta.")

    # Mostrar la palabra oculta
    print("\nPalabra:", mostrar_palabra_oculta(palabra))

    # Solicitar una primera letra al jugador
    letra = input("\nIngresa una letra: ").strip().upper()

    # Validar la entrada
    if validar_entrada(letra):
        print("\nLetra ingresada correctamente.")
        print("La letra seleccionada fue:", letra)
    else:
        print("\nError: debes ingresar una sola letra válida.")

    print("\nPrimer avance del proyecto finalizado.")


# Ejecutar el programa
if __name__ == "__main__":
    iniciar_avance()
