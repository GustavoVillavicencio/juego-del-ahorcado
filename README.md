# Juego del Ahorcado

## 1. Información general

- **Nombre del proyecto:** Juego del Ahorcado tradicional en Python.
- **Integrante:** Segundo Villavicencio.
- **Institución:** Universidad Internacional del Ecuador (UIDE).
- **Carrera:** Ingeniería de Software.
- **Fecha de entrega:** 9 de diciembre de 2026.

## 2. Descripción del proyecto

El Juego del Ahorcado es una aplicación desarrollada en Python que adapta a un entorno digital el tradicional juego de adivinar una palabra. El programa se ejecuta en la consola y permite que una persona descubra una palabra secreta ingresando letras.

En cada partida, el sistema selecciona aleatoriamente una palabra de acuerdo con el nivel de dificultad elegido. El jugador dispone de una cantidad limitada de intentos y recibe información sobre las letras utilizadas, los aciertos y los errores.

## 3. Problema y propósito

Los juegos tradicionales también pueden trasladarse a entornos digitales mediante el desarrollo de programas informáticos. Este proyecto toma el Juego del Ahorcado como ejemplo práctico para convertir una actividad recreativa conocida en una aplicación interactiva.

Además de ofrecer una alternativa de entretenimiento, el juego puede servir como ejercicio de reconocimiento de letras, atención, deducción y vocabulario. Estos son beneficios potenciales de la actividad; no representan resultados de una evaluación formal realizada a jugadores.

## 4. Objetivo del sistema

Desarrollar una aplicación de consola en Python que permita jugar al Ahorcado mediante la selección aleatoria de palabras, la validación de letras ingresadas y el control de intentos, incorporando diferentes niveles de dificultad y opciones para repetir o finalizar una partida.

## 5. Funcionalidades principales

- Presentar un menú principal para iniciar una partida, consultar las instrucciones o salir.
- Permitir seleccionar tres niveles de dificultad: fácil, medio y difícil.
- Seleccionar aleatoriamente una palabra según el nivel elegido.
- Mostrar la palabra oculta mediante guiones y revelar las letras acertadas.
- Validar que el jugador ingrese una sola letra del alfabeto.
- Convertir las letras ingresadas a mayúsculas para realizar la comparación.
- Evitar que una letra utilizada anteriormente se contabilice nuevamente.
- Descontar un intento cuando la letra ingresada no pertenece a la palabra.
- Mostrar en consola las etapas del dibujo del ahorcado.
- Identificar cuándo el jugador gana o pierde y revelar la palabra al finalizar.
- Permitir jugar otra partida, regresar al menú principal o salir del programa.

## 6. Niveles de dificultad

| Nivel | Intentos disponibles |
|---|---:|
| Fácil | 8 |
| Medio | 6 |
| Difícil | 4 |

## 7. Herramientas y tecnologías

- **Lenguaje:** Python 3.
- **Entorno de desarrollo:** Visual Studio Code.
- **Control de versiones:** Git.
- **Repositorio:** GitHub.
- **Diseño de diagramas:** diagrams.net (Draw.io).

El programa utiliza las herramientas y estructuras básicas de Python, como variables, listas, diccionarios, funciones, estructuras condicionales y ciclos repetitivos. Para jugar no se requiere conexión a Internet ni una base de datos, una vez que el código está disponible en el equipo.

## 8. Estructura del proyecto

```text
juego-del-ahorcado/
│
├── diagramas/       # Diagramas funcionales y de arquitectura
├── src/
│   └── main.py      # Código fuente principal
├── .gitignore
└── README.md        # Documentación del proyecto
```

## 9. Requisitos y ejecución

**Requisito:** tener Python 3 instalado en el equipo.

Para ejecutar el proyecto desde la carpeta principal del repositorio, abrir una terminal y escribir:

```bash
python src/main.py
```

En algunos equipos puede ser necesario utilizar `python3` en lugar de `python`.

## 10. Relación con el impacto de las nuevas tecnologías en la sociedad

El proyecto muestra cómo el desarrollo de software permite adaptar una actividad recreativa tradicional a un formato digital e interactivo. Mediante una aplicación sencilla, el usuario puede jugar desde un computador y elegir entre distintos niveles de dificultad.

Su aporte es principalmente educativo y demostrativo: evidencia que los conocimientos de programación pueden utilizarse para crear soluciones informáticas funcionales a partir de actividades conocidas. También plantea un uso recreativo de la tecnología que puede favorecer la práctica de habilidades como la atención, la identificación de letras y la deducción durante el juego.

## 11. Alcance y limitaciones

- El sistema está diseñado para un solo jugador.
- La interacción se realiza mediante la consola; no cuenta con una interfaz gráfica.
- Las palabras disponibles están definidas previamente en el código y organizadas por dificultad.
- El programa no guarda historiales, puntajes ni estadísticas de las partidas.
- No incluye modo multijugador ni conexión a servicios en línea.

Estas limitaciones delimitan el alcance de esta versión académica y permiten identificar posibles mejoras para versiones futuras.
