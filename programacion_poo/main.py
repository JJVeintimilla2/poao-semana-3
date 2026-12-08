# Punto de entrada del programa POO: crea objetos Mascota y ejecuta sus métodos.

from mascota import Mascota


def main():
    # Creación de al menos dos objetos de la clase Mascota
    mascota1 = Mascota("Rocky", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)

    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("-" * 45)

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()