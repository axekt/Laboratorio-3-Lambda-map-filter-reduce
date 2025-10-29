from functools import reduce

# Ejercicio 4: Concatenar todas las cadenas de la lista ["Hola", "Mundo", "i"] usando reduce()

cadenas = ["Hola", "Mundo", "i"]

resultado = reduce(lambda a, b: a + b, cadenas)

print(f"Lista: {cadenas}")
print(f"Concatenación: {resultado}")
