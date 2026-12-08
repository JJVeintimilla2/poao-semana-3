# Semana 3 - Programación Tradicional vs. Programación Orientada a Objetos

**Estudiante:** VEINTIMILLA BRIONES JOSE JESUS

## Descripción de los programas

Este proyecto implementa un pequeño sistema de gestión de mascotas (nombre, especie y edad) bajo dos enfoques en Python:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Utiliza variables y funciones (`registrar_mascota`, `mostrar_mascota` y `main`) para pedir los datos por teclado y mostrarlos de forma organizada, sin usar clases ni objetos.
2. **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** Define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`. En `main.py` se crean objetos de `Mascota` y se ejecutan sus métodos.

## Reflexión sobre las diferencias encontradas

En la programación tradicional, el trabajo se organiza alrededor de funciones que reciben y devuelven datos. Para tareas puntuales es directo y rápido, pero si el sistema crece y hay que manejar más datos y comportamientos, coordinar funciones y variables sueltas puede volverse más pesado.

En la programación orientada a objetos, los atributos y métodos de una mascota viven juntos dentro de la clase `Mascota`. Cada objeto mantiene su propia información y responde a sus propios métodos, lo que facilita ordenar el código y ampliarlo sin desordenar el resto del programa.