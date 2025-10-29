#ejercicio 1

contador = iter(range(10, 16))

print("Contador del 10 al 15 usando next():")
try:
    print(next(contador))
    print(next(contador))
    print(next(contador))
    print(next(contador))
    print(next(contador))
    print(next(contador))
    print(next(contador))  # Esto lanzará StopIteration
except StopIteration:
    print("Se terminaron los elementos")

