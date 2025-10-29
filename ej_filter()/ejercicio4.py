# Ejercicio 4: Filtrar los números impares de la lista [1,2,3,4,5,6,7,8,9,10] usando filter()

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Función para verificar si un número es impar
def es_impar(num):
    return num % 2 != 0

# Usar filter() para obtener solo los números impares
numeros_impares = list(filter(es_impar, numeros))

print("Lista original:", numeros)
print("Números impares:", numeros_impares)
