# Ejercicio 3: Dada la lista ["uno","dos","tres"], crear otra lista con la longitud de cada palabra usando map()

palabras = ["uno", "dos", "tres"]

# Usar map() para obtener la longitud de cada palabra
longitudes = list(map(len, palabras))

print("Palabras:", palabras)
print("Longitudes:", longitudes)
