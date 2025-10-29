#ejercicio 3

class GeneradorCuadrados:
    def __iter__(self):
        for numero in range(1, 11):
            yield numero ** 2

# Ejemplo de uso
generador = GeneradorCuadrados()
print("Cuadrados de los números del 1 al 10:")
for cuadrado in generador:
    print(cuadrado)