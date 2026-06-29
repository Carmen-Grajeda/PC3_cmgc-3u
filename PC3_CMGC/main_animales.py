# Carmen Grajeda Chaicoj
# Ejercicio 1


import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format(" Carmen Grajeda  ")
print(Fore.CYAN   + titulo + Style.RESET_ALL)
print(Fore.LIGHTMAGENTA_EX   + " ")


# Importamos las clases Perro, Gato y la función probar_animal desde el módulo 'animales'
from animales_cmgc import Perro, Gato, probar_animal


def main():
    # Iniciamos un bucle infinito para que el menú se muestre repetidamente hasta que el usuario decida salir
    while True:
        # Definimos el texto del menú de opciones que se mostrará en la consola
        menu = """
        🐾 PROGRAMA DE ANIMALES 🐾
        1 - 🐶 Crear Perro
        2 - 🐱 Crear Gato
        3 - ❌ Salir
        Ingrese una opción: """

        # Solicitamos al usuario que ingrese una opción basándose en el menú definido arriba
        opcion = input(menu)

        # Evaluamos si la opción ingresada por el usuario es la '1' (Crear Perro)
        if opcion == '1':
            # Pedimos los datos específicos requeridos para registrar al perro
            nombre = input("🐶 Ingrese el nombre del perro: ")
            raza = input("🦴 Ingrese la raza del perro: ")
            # Instanciamos un objeto de la clase Perro con el nombre y la raza proporcionados
            perro = Perro(nombre, raza)
            # Ejecutamos la función para probar y procesar el objeto del perro creado
            probar_animal(perro)

        # Evaluamos si la opción ingresada por el usuario es la '2' (Crear Gato)
        elif opcion == '2':
            # Pedimos los datos específicos requeridos para registrar al gato
            nombre = input("🐱 Ingrese el nombre del gato: ")
            color = input("🎨 Ingrese el color del gato: ")
            # Instanciamos un objeto de la clase Gato con el nombre y el color proporcionados
            gato = Gato(nombre, color)
            # Ejecutamos la función para probar y procesar el objeto del gato creado
            probar_animal(gato)

        # Evaluamos si la opción ingresada por el usuario es la '3' (Salir del programa)
        elif opcion == '3':
            # Mostramos un mensaje de despedida y rompemos el bucle 'while' para finalizar la ejecución
            print("🚪 Cerrando sistema...")
            break

        # Si el usuario ingresa cualquier otra opción que no sea 1, 2 o 3, se maneja el error
        else:
            # Informamos al usuario que la opción no es válida para que lo intente nuevamente
            print("⚠️ Opción incorrecta, intente de nuevo.")


# Punto de entrada estándar de Python para asegurar que el método main() solo se ejecute si el archivo se corre directamente
if __name__ == '__main__':
    main()