# Ejercicio 1: Dada la lista [1,2,3,4,5], crear otra lista con cada elemento multiplicado por 10 usando map()

lista = [1, 2, 3, 4, 5]

# Usar map() para multiplicar cada elemento por 10
resultado = list(map(lambda x: x * 10, lista))

print("Lista original:", lista)
print("Lista multiplicada por 10:", resultado)
