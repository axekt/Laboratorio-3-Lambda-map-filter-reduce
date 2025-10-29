from functools import reduce

# Ejercicio 2: Multiplicar todos los elementos de la lista [2,3,4] usando reduce()

numeros = [2, 3, 4]

resultado = reduce(lambda a, b: a * b, numeros)

print(f"Lista: {numeros}")
print(f"Multiplicación total: {resultado}")
