# Ejercicio 2
# Carmen Mishell Grajeda Chaicoj

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format(" Carmen Grajeda  ")
print(Fore.CYAN   + titulo + Style.RESET_ALL)
print(Fore.LIGHTMAGENTA_EX   + " ")


# Importamos las clases y funciones necesarias desde el módulo figuras
from figuras_cmgc import Rectangulo, Circulo, probar_figura


def main():
    # Bucle infinito para repetir el menú hasta que el usuario decida salir
    while True:
        # Definición del menú interactivo en consola
        menu = """
        🔺 AREA Y PERIMETRO DE FIGURAS GEOMETRICAS 🔻

        1 - 🟩 Rectangulo
        2 - 🔵 Circulo
        3 - ❌ Salir
        Ingrese una Opcion: """

        # Captura la opción seleccionada por el usuario
        opcion = input(menu)

        # Opción 1: Cálculos para el Rectángulo
        if opcion == '1':
            base = float(input('🟩 Ingrese Base: '))
            altura = float(input('📐 Ingrese Altura: '))
            r = Rectangulo(base, altura)
            probar_figura(r)

        # Opción 2: Cálculos para el Círculo
        elif opcion == '2':
            radio = float(input('🔵 Ingrese Radio: '))
            c = Circulo(radio)
            probar_figura(c)

        # Opción 3: Salir del programa
        elif opcion == '3':
            print('🚪 Cerrando sistema...')
            break

        # Control de opciones no válidas
        else:
            print('⚠️ Opcion incorrecta')


# Punto de entrada para ejecutar el programa
if __name__ == '__main__':
    main()

