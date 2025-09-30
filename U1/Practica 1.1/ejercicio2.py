import ejercicio1

def saludar(nombre) :
    return f"¡Hola {nombre}!"

def calcularIMC(peso, altura) :
    return peso / (altura ** 2)

print(saludar(ejercicio1.nombre))
peso = float(input("Ingresa tu peso: "))
imc = calcularIMC(peso,ejercicio1.altura)
print(f"Tu IMC es de {imc:.2f}")