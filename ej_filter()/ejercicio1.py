# Ejercicio 1: Filtrar los números pares de la lista [1,2,3,4,5,6,7,8,9,10] usando filter()

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Función para verificar si un número es par
def es_par(num):
    return num % 2 == 0

# Usar filter() para obtener solo los números pares
numeros_pares = list(filter(es_par, numeros))

print("Lista original:", numeros)
print("Números pares:", numeros_pares)
