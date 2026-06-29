# Ejercicio 2
# Carmen Mishell Grajeda Chaicoj

import math


# Clase base para todas las figuras geométricas
class Figura(object):
    def __init__(self, nombre):
        self.nombre = nombre

    def area(self):
        pass

    def perimetro(self):
        pass


# Clase para representar un Rectángulo
class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.nombre = __class__.__name__
        self.base = base
        self.altura = altura

    # Calcula el área: base por altura
    def area(self):
        return self.base * self.altura

    # Calcula el perímetro: suma de todos sus lados
    def perimetro(self):
        return 2 * self.base + 2 * self.altura

    def __str__(self):
        return f'{self.nombre}[base:{self.base} altura:{self.altura}]'


# Clase para representar un Círculo
class Circulo(Figura):
    def __init__(self, radio):
        self.nombre = __class__.__name__
        self.radio = radio

    # Calcula el área usando pi por radio al cuadrado
    def area(self):
        return math.pi * self.radio * self.radio

    # Calcula el perímetro (longitud de la circunferencia)
    def perimetro(self):
        return 2 * math.pi * self.radio

    def __str__(self):
        return f'{self.nombre}[radio:{self.radio}]'


# Función para mostrar los resultados de cualquier figura
def probar_figura(figura):
    print(f"📐 {figura}")
    print(f"🟩 Area: {figura.area()}")
    print(f"🔄 Perimetro: {figura.perimetro()}")