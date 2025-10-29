# Ejercicio 3: Crear una función lambda que reciba una lista y devuelva el primer elemento.

primer_elemento = lambda lista: lista[0] if lista else None

# Pruebas
print(f"Primer elemento de [1, 2, 3]: {primer_elemento([1, 2, 3])}")
print(f"Primer elemento de ['a', 'b', 'c']: {primer_elemento(['a', 'b', 'c'])}")
print(f"Primer elemento de [100]: {primer_elemento([100])}")
print(f"Primer elemento de []: {primer_elemento([])}")
