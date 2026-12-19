# ============================================================
#  EJERCICIO 12 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Dada una lista de números, imprimir solo los mayores a 10.
# ============================================================

numeros = [5, 12, 8, 20, 3, 15, 7, 25]

for numero in numeros:
    if numero > 10:
        print(numero)
"""
traceo
iteracion     numero         condicion      resultado
1               5           5 > 10 falso, no lo imprime
2              12          12 > 10 true, lo imprime
3               8           8 > 10 falso, no lo imprime
4              20          20 > 10 true, lo imprime
5               3           3 > 10 falso, no lo imprime
6              15          15 > 10 true, lo imprime
7               7           7 > 10 falso, no lo imprime 
8              25          25 > 10 true, lo imprime

salida por el print es: 12, 20, 15, 25
"""
# 🧠#*Concepto clave que se denomina: FILTRO
#* se llama filtrar una lista: recorrer una colección y quedarse solo con los elementos 
#* que cumplen una condición.
#______________________________________________________________________________________

#! ¿Se podria ordenar los numeros de la salida de menor a mayor o de mayor a menor? hay tres metodos:
"""
1.-Se puede ordenar con sort pero la lista original cambia
numeros.sort() # sort significa calsificar

2.-Se puede ordenar con sorted la lista original no cambia
sorted(numeros) #sorted significa ordenado

3.-Ordenar de mayor a menor o de menor a mayor 
sort(reverse=True) o sorted(numeros, reverse=True) de mayor a menor
sort(reverse=False) o sorted(numeros, reverse=False) de menor a mayor

================================================================================
EJEMPLO 1: sort()
================================================================================
    numeros = [5, 12, 8, 20, 3, 15, 7, 25]
    numeros.sort()
    print(numeros)
    
    Salida: [3, 5, 7, 8, 12, 15, 20, 25]
    → La lista original QUEDÓ MODIFICADA

================================================================================
EJEMPLO 2: sorted()
================================================================================
    numeros = [5, 12, 8, 20, 3, 15, 7, 25]
    nueva = sorted(numeros)
    print(numeros)     # → [5, 12, 8, 20, 3, 15, 7, 25] (intacta)
    print(nueva)       # → [3, 5, 7, 8, 12, 15, 20, 25] (nueva lista)

================================================================================
ORDEN DESCENDENTE (de mayor a menor): (si se quiere realizar de menor a mayor utilizar reverse=False)
================================================================================
    
OPCIÓN A: Querés modificar la lista original e imprimirla
    numeros = [5, 12, 8, 20, 3, 15, 7, 25]
    numeros.sort(reverse=True)        # Modifica la lista, no devuelve nada
    print(numeros)                    # Imprimís la lista original modificada # fijate el print !!!
    # Salida: [3, 5, 7, 8, 12, 15, 20, 25]
----------------------------------------------------------------------------------

OPCIÓN B: Querés crear una lista NUEVA ordenada y conservar la original
    numeros = [5, 12, 8, 20, 3, 15, 7, 25]
    nueva_ordenados = sorted(numeros, reverse=True)  # Devuelve lista nueva
    print(nueva_ordenados)             # Imprimís la lista nueva # fijate el print !!!
    # Salida: [3, 5, 7, 8, 12, 15, 20, 25]

    print(numeros)                     # La original sigue intacta
    # Salida: [5, 12, 8, 20, 3, 15, 7, 25]
===============================================================================
"""
#! en una lista aplicar sort, sorted, sort(reverse=True) y sorted(reverse=True)
# sort

numeros = [5, 12, 8, 20, 3, 15, 7, 25]
numeros.sort()
print(numeros) #* salida [3, 5, 7, 8, 12, 15, 20, 25]

#sorted
numeros = [5, 12, 8, 20, 3, 15, 7, 25]
numeros_ordenados = sorted(numeros)
print(numeros_ordenados) #! salida del print [3, 5, 7, 8, 12, 15, 20, 25]
print(numeros) #! salida del print lista intacta no se pierde como en sort [5, 12, 8, 20, 3, 15, 7, 25]


#sort(reverse.True)
numeros = [5, 12, 8, 20, 3, 15, 7, 25]
numeros.sort(reverse=True)
print(numeros) #! salida del print [25, 20, 15, 12, 8, 7, 5, 3]

#sorted
numeros = [5, 12, 8, 20, 3, 15, 7, 25]
nueva_ordenados = sorted(numeros, reverse=True)
print(nueva_ordenados) #! salida del print [25, 20, 15, 12, 8, 7, 5, 3]
print(numeros)#! salida del print lista intacta no se pierde como en sort [5, 12, 8, 20, 3, 15, 7, 25]

