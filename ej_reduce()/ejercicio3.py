from functools import reduce

# Ejercicio 3: Encontrar el número mayor de la lista [7,3,9,1,5] usando reduce()

numeros = [7, 3, 9, 1, 5]

resultado = reduce(lambda a, b: a if a > b else b, numeros)

print(f"Lista: {numeros}")
print(f"Número mayor: {resultado}")
