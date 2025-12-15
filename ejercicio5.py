class OperadorInvalido(Exception):
    pass

def calcular(operacion):
    print(f"\nOperacion ingresada: '{operacion}'")
    
    try:
        print("Separando componentes...")
        partes = operacion.split()
        
        if len(partes) != 3:
            raise ValueError("Formato invalido. Debe tener 3 elementos separados por espacios")
        
        print(f"Parte 1: {partes[0]}")
        print(f"Parte 2 (operador): {partes[1]}")
        print(f"Parte 3: {partes[2]}")
        
        print("\nValidando que numero1 y numero2 sean numeros validos...")
        numero1 = float(partes[0])
        print(f"numero1 = {numero1} (valido)")
        
        numero2 = float(partes[2])
        print(f"numero2 = {numero2} (valido)")
        
        operador = partes[1]
        print(f"\nValidando operador '{operador}'...")
        
        if operador not in ['+', '-', '*', '/']:
            raise OperadorInvalido("El operador debe ser +, -, * o /")
        
        print(f"Operador '{operador}' es valido")
        
        print("\nRealizando la operacion...")
        
        if operador == '+':
            resultado = numero1 + numero2
            print(f"{numero1} + {numero2} = {resultado}")
        elif operador == '-':
            resultado = numero1 - numero2
            print(f"{numero1} - {numero2} = {resultado}")
        elif operador == '*':
            resultado = numero1 * numero2
            print(f"{numero1} * {numero2} = {resultado}")
        elif operador == '/':
            if numero2 == 0:
                raise ZeroDivisionError("No se puede dividir entre cero")
            resultado = numero1 / numero2
            print(f"{numero1} / {numero2} = {resultado}")
        
        print(f"\nResultado final: {resultado}")
        
    except ValueError as e:
        print(f"\nERROR DE VALOR")
        print(f"Debes ingresar numeros validos")
        print(f"Detalle: {e}")
    except ZeroDivisionError as e:
        print(f"\nERROR DE DIVISION POR CERO")
        print(f"{e}")
    except OperadorInvalido as e:
        print(f"\nERROR DE OPERADOR INVALIDO")
        print(f"{e}")

print("=== CALCULADORA CON MANEJO DE EXCEPCIONES ===")
print("Formato: numero operador numero")
print("Ejemplo: 10 / 2")
print("Operadores validos: + - * /")
print("Escribe 'salir' para terminar\n")

while True:
    operacion = input("Ingrese la operacion: ")
    
    if operacion.lower().strip() == "salir":
        print("\nSaliendo de la calculadora...")
        break
    
    calcular(operacion)
    print()