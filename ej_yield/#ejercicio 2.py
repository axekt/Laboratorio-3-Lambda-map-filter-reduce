#ejercicio 2 

def filtrar_impares(lista_numeros):
    for numero in lista_numeros:
        if numero % 2 != 0:
            yield numero

# Ejemplo de uso
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
print("Lista original:", numeros)
print("Números impares:")
for impar in filtrar_impares(numeros):
    print(impar)