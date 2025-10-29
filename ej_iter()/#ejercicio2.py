#ejercicio2

class GeneradorImpares:
    def __init__(self, inicio, fin):
        self.inicio = inicio
        self.fin = fin
    
    def generar(self):
        """Método generador que devuelve números impares"""
        for numero in range(self.inicio, self.fin + 1):
            if numero % 2 != 0:
                yield numero

# Uso del generador
print("Números impares del 1 al 20:")
generador = GeneradorImpares(1, 20)

for impar in generador.generar():
    print(impar, end=" ")

print("\n\n--- Recorriendo nuevamente ---")
for impar in generador.generar():
    print(impar, end=" ")