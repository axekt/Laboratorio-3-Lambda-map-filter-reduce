# Ejercicio 3: Filtrar los números mayores a 50 de la lista [10,60,30,80,50,100]

numeros = [10, 60, 30, 80, 50, 100]

# Función para verificar si un número es mayor a 50
def mayor_que_50(num):
    return num > 50

# Usar filter() para obtener solo los números mayores a 50
numeros_mayores = list(filter(mayor_que_50, numeros))

print("Lista original:", numeros)
print("Números mayores a 50:", numeros_mayores)
