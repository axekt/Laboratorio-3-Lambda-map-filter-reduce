from functools import reduce

# Ejercicio 1: Sumar todos los elementos de la lista [5,10,15,20] usando reduce()

numeros = [5, 10, 15, 20]

resultado = reduce(lambda a, b: a + b, numeros)

print(f"Lista: {numeros}")
print(f"Suma total: {resultado}")
