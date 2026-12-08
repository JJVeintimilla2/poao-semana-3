# Definición de la clase Mascota para representar una mascota del mundo real.


class Mascota:
    def __init__(self, nombre, especie, edad):
        # Atributos básicos de cada mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos principales de la mascota."""
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self):
        """Simula el sonido característico según la especie registrada."""
        especie_limpia = self.especie.strip().lower()

        if especie_limpia in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_limpia in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_limpia in ("ave", "pájaro", "pajaro", "loro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = f"La mascota {self.nombre} emite un sonido."

        print(f"{self.nombre} ({self.especie}) dice: {sonido}")