# Ejercicio 3
# Carmen Mishell Grajeda Chaicoj

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format(" Carmen Grajeda  ")
print(Fore.CYAN   + titulo + Style.RESET_ALL)
print(Fore.LIGHTMAGENTA_EX   + " ")



class Universidad:
    def __init__(self, Nombre):
        self.Nombre = Nombre


# Clase Carrera (especialidad del estudiante)
class Carrera:
    def carrera(self, especialidad):
        self.especialidad = especialidad


# Clase Estudiante que hereda de Universidad y Carrera
class Estudiante(Universidad, Carrera):
    def datos(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

        # Imprimir los datos completos del estudiante
        print("")
        print(f"🎓 El nombre del estudiante es {self.nombre}, tiene {self.edad} años, "
              f"🔬 su especialidad es {self.especialidad}. Estudia en la Universidad {self.Nombre}.")


# Crear objeto Estudiante
persona = Estudiante("Harvard")

# Asignar la especialidad
persona.carrera("Ingeniería Mecatrónica")

# Asignar nombre y edad, e imprimir resultados
persona.datos(nombre="Carmen", edad=17)

