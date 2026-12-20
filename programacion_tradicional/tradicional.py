def registrar_mascota():
    """Pide por teclado los datos de la mascota y los devuelve."""
    print("=== Registro de mascota ===")
    nombre = input("Nombre: ")
    especie = input("Especie (perro, gato, etc.): ")
    edad = input("Edad (en años): ")
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    print("\n--- Información de la mascota ---")
    print("Nombre :", nombre)
    print("Especie:", especie)
    print("Edad   :", edad, "años")
    print("---------------------------------")


def main():
    # Los datos viven en variables sueltas y las funciones trabajan con ellas
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


main()
