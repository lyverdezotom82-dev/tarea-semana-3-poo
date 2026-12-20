from mascota import Mascota


def main():
    mascota1 = Mascota("Firulais", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    print()
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


main()
