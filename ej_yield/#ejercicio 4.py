#ejercicio 4

def fibonacci():
    a, b = 0, 1
    contador = 0
    while contador < 10:
        yield a
        a, b = b, a + b
        contador += 1


print("Los primeros 10 números de la serie de Fibonacci:")
for num in fibonacci():
    print(num)


#recordatorio sobre como conoci fibonacci gracias a la serie de anime "secret of the silent witch"
#la cual la protagonista la "canta" usando la venta de cerdos para poder relajarse ante sus ansiedad en un momento pero se deja llevar 
#tanto que llaga a numero muy elevados.

#ahora como funciona fibonacci (mas que nada para mi mismo y por que me ecanto lo simple y curioso que es)
#la sucecion de fibonacci es una secuencia de numeros donde cada numero es la suma de los dos anteriores
#comenzando con 0 y 1, la secuencia es: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

#o explicado mas simple funciona asi: 
#1. Comienza con dos números iniciales: 0 y 1.
#2. El siguiente número en la secuencia se obtiene sumando los dos números anteriores.
#3. Este proceso se repite para generar más números en la secuencia.
#4. En este generador, se utiliza un contador para asegurarse de que solo se generen los primeros 10 números de la secuencia.