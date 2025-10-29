#ejercicio4

class IteradorMayusculas:
    def __init__(self, lista_cadenas):
        self.lista_cadenas = lista_cadenas
        self.indice = 0
    
    def __iter__(self):
        """Retorna el iterador"""
        return self
    
    def __next__(self):
        """Devuelve la siguiente cadena en mayúsculas"""
        if self.indice >= len(self.lista_cadenas):
            raise StopIteration
        
        cadena_mayuscula = self.lista_cadenas[self.indice].upper()
        self.indice += 1
        return cadena_mayuscula

# Uso
palabras = ["hola", "mundo", "python", "es", "genial"]

print("Lista original:")
print(palabras)

print("\nLista en mayúsculas:")
iterador = IteradorMayusculas(palabras)
for palabra in iterador:
    print(palabra)