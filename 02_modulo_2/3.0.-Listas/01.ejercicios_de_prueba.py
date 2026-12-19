
#! Crear y mostrar
"""
Creá una lista llamada temperaturas con los valores: 36.5, 37.0, 36.8, 37.2, 36.9.
Mostrá:
1.-El primer valor.
2.-El último valor (usando índice negativo).
3.-La cantidad de elementos.
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

temperaturas = [36.5, 37.0, 36.8, 37.2, 36.9]
print(f"El primer valor es: {temperaturas[0]}")
print(f"El ultimo valor es: {temperaturas[-1]}")
cantidad = len(temperaturas) 
print(f"La cantidad de temperaturas es de: {cantidad}")
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#! Modificar
"""
Partiendo de nombres = ["Ana", "Luis", "Pedro"]:
Agregá "María" al final.
Insertá "Juan" en la posición 1. 
Eliminá "Pedro" por valor.
Mostrá la lista final.
"""

nombres = ["Ana", "Luis", "Pedro"]
nombres.append("Maria") #! agrega al final de la lista
nombres.insert(1, "Juan") #* Insertar en una posición específica, no olvidar 0 1 2 3 ...posicion 1 !!!
nombres.remove("Pedro") #? elimina por valor conocido, es decir elemento de la lista conocido
print(f"La lista de nombres ahora es: {nombres}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#!Slicing -fetear-cortar-
"""
Dada numeros = [10, 20, 30, 40, 50, 60, 70, 80]:
Obtené los primeros 3 elementos.
Obtené los últimos 4.
Obtené los elementos de índice par (0, 2, 4, 6).
Obtené la lista invertida.
Obtené la lista desde el 40 en adelante
"""
numeros = [10, 20, 30, 40, 50, 60, 70, 80]

#* Obtené los primeros 3 elementos
print(numeros[:3:])

#*Obtené los últimos 4.
print(numeros[:-4:])

#*Obtené los elementos de índice par (0, 2, 4, 6).
print(numeros[::2])

#*Obtené la lista invertida.
print(numeros[::-1])

#*Obtené la lista desde el indice 3 en adelante
print(numeros[3:])

#--------------------------------------------
print("-" * 50)
#--------------------------------------------