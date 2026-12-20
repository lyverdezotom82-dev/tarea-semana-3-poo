class Mascota:
    def __init__(self, nombre, especie, edad):
        # Atributos: los datos pertenecen al objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota."""
        print("--- Información de la mascota ---")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    def hacer_sonido(self):
        especie = self.especie.lower()
        if especie == "perro":
            sonido = "Guau guau"
        elif especie == "gato":
            sonido = "Miau"
        else:
            sonido = "..."
        print(f"{self.nombre} dice: {sonido}")
