#ejercicio 1


def generar_pares():
    numero = 2
    contador = 0
    while contador < 10:
        yield numero
        numero += 2
        contador += 1


print("Los primeros 10 números pares:")
for par in generar_pares():
    print(par)





#el comentario de abajo es para acordarme a mi mismo ya que previene confusiones futuras y me ayudara a
#recordar como funciona yield en este caso  :D


#como funciona yeld en este caso
# La función generar_pares es un generador que produce los primeros 10 números pares.
# Cada vez que se llama a yield, la función devuelve el valor actual de numero y pausa su ejecución,
# manteniendo su estado para la próxima llamada. Cuando se itera sobre el generador, se reanuda la ejecución
# desde el punto donde se pausó, incrementando numero en 2 y contador en 1 hasta que se hayan generado 10 números pares.

#o en palabras mas simples
# La función generar_pares utiliza yield para producir una secuencia de números pares uno a la vez.
# Cada vez que se encuentra con yield, devuelve el número par actual y pausa su ejecución,
# permitiendo que el bucle for en el código principal reciba ese valor.
# Cuando el bucle for solicita el siguiente valor, la función reanuda su ejecución justo después del yield,
# incrementa el número par y el contador, y continúa hasta que se han generado 10 números pares.