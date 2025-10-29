# Ejercicio 2: Filtrar las palabras que empiezan con "p" de la lista ["perro","gato","pato","hamster"]

palabras = ["perro", "gato", "pato", "hamster"]

# Función para verificar si una palabra empieza con "p"
def empieza_con_p(palabra):
    return palabra.startswith("p")

# Usar filter() para obtener solo las palabras que empiezan con "p"
palabras_con_p = list(filter(empieza_con_p, palabras))

print("Lista original:", palabras)
print("Palabras que empiezan con 'p':", palabras_con_p)
