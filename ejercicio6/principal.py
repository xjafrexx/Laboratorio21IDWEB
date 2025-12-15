import geometria

r = geometria.Rectangulo(10, 5)
t = geometria.Triangulo(6, 8, 6, 8, 10)
c = geometria.Circulo(4)

figuras = [r, t, c]

print("=== FIGURAS GEOMETRICAS ===\n")

for figura in figuras:
    figura.mostrar_datos()