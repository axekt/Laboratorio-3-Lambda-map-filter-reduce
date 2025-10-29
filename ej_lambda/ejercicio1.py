# Ejercicio 1: Crear una función lambda que reciba dos números y devuelva el mayor.

mayor = lambda a, b: a if a > b else b

# Pruebas
print(f"Mayor entre 5 y 10: {mayor(5, 10)}")
print(f"Mayor entre 20 y 15: {mayor(20, 15)}")
print(f"Mayor entre -5 y -10: {mayor(-5, -10)}")
