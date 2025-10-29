# Ejercicio 2: Crear una lista con los cuadrados de todos los números pares del 1 al 20
cuadrados_pares = [n**2 for n in range(1, 21) if n % 2 == 0]
print(cuadrados_pares)
