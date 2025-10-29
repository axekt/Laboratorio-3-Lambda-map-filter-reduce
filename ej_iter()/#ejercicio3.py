#ejercicio3

class GeneradorCuadradosPuro:
    def __init__(self, limite):
        self.limite = limite

    def obtener_lista_completa(self):
        """Devuelve la lista completa de cuadrados"""
        return [i**2 for i in range(1, self.limite + 1)]

# Uso
cuadrados = GeneradorCuadradosPuro(10)
print(cuadrados.obtener_lista_completa())