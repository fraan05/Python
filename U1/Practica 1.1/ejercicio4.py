while True:
    try:
        edad = int(input("Ingresa tu edad:  "))
        break
    except ValueError:
        print(f"Debes ingresar una edad valida!!!!")

while True:
    try:
        altura = float(input("Ingresa tu altura: "))
        break
    except ValueError:
        print(f"Debes ingresar una altura valida!!!!")

print(f"Edad: {edad}, Altura: {altura}")