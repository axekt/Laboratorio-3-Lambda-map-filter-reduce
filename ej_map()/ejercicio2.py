# Ejercicio 2: Convertir la lista de grados Celsius [0, 10, 20, 30] a Fahrenheit usando map() y una función lambda

celsius = [0, 10, 20, 30]

# Fórmula: F = (C * 9/5) + 32
fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))

print("Grados Celsius:", celsius)
print("Grados Fahrenheit:", fahrenheit)
