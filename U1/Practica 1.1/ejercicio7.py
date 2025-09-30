entrada = input("Ingresa números separados por coma: ") 
numeros = [int(n) for n in entrada.split(",")]

suma = sum(numeros)
promedio = suma / len(numeros)
maximo = max(numeros)
minimo = min(numeros)

print(f"La suma es de {suma}, el promedio es de {promedio}, el máximo es de {maximo}, el mínimo es de {minimo}")