import sys

if len(sys.argv) != 4:
    print("Uso: python calculadora.py <num1> <operador> <num2>")
    sys.exit(1)

num1 = float(sys.argv[1])
operador = sys.argv[2]
num2 = float(sys.argv[3])

if operador == "+":
    resultado = num1 + num2
elif operador == "-":
    resultado = num1 - num2
elif operador == "*":
    resultado = num1 * num2
elif operador == "/":
    resultado = num1 / num2
else:
    print("Operador no válido. Usa +, -, * o /")
    sys.exit(1)

print(f"Resultado: {num1} {operador} {num2} = {resultado}")