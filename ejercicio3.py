import math

class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    def area(self):
        return self.base * self.altura
    
    def perimetro(self):
        return 2 * (self.base + self.altura)
    
    def mostrar_datos(self):
        print(f"Rectangulo - Base: {self.base}, Altura: {self.altura}")
        print(f"Area: {self.area()}")
        print(f"Perimetro: {self.perimetro()}")
        print()

class Triangulo:
    def __init__(self, base, altura, lado1, lado2, lado3):
        self.base = base
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3
    
    def area(self):
        return (self.base * self.altura) / 2
    
    def perimetro(self):
        return self.lado1 + self.lado2 + self.lado3
    
    def mostrar_datos(self):
        print(f"Triangulo - Base: {self.base}, Altura: {self.altura}")
        print(f"Area: {self.area()}")
        print(f"Perimetro: {self.perimetro()}")
        print()

class Circulo:
    def __init__(self, radio):
        self.radio = radio
    
    def area(self):
        return math.pi * self.radio ** 2
    
    def perimetro(self):
        return 2 * math.pi * self.radio
    
    def mostrar_datos(self):
        print(f"Circulo - Radio: {self.radio}")
        print(f"Area: {self.area():.2f}")
        print(f"Perimetro: {self.perimetro():.2f}")
        print()

r = Rectangulo(5, 3)
t = Triangulo(4, 6, 4, 5, 6)
c = Circulo(7)

figuras = [r, t, c]

for figura in figuras:
    figura.mostrar_datos()
    