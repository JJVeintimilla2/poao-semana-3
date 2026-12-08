# Programa de gestión de mascotas bajo el enfoque de Programación Tradicional
# No utiliza clases ni objetos; se apoya en variables y funciones.


def registrar_mascota():
    """Solicita los datos de una mascota por teclado y los devuelve."""
    print("\n--- Registro de mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie (perro, gato, ave, etc.): ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Por favor, ingrese un número entero válido para la edad.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma organizada la información registrada de la mascota."""
    print("\n=== Información de la mascota ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} {'año' if edad == 1 else 'años'}")
    print("=================================")


def main():
    """Función principal que coordina el registro y la visualización."""
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
    mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)


if __name__ == "__main__":
    main()