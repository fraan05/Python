import emoji

peso = float(input("Ingresa tu peso: "))
altura = float(input("Ingresa tu altura: "))

imc = peso / (altura ** 2)

if imc < 18.5:
    estado = "Bajo peso " + emoji.emojize(":warning:", language="alias")
elif imc < 25:
    estado = "Normal " + emoji.emojize(":smile:", language="alias")
else:
    estado = "Sobrepeso " + emoji.emojize(":exclamation:", language="alias")

print(f"Tu IMC es {imc:.2f} → {estado}")
