
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
============================================================
  BLOQUE 9 — len() : longitud de la lista  (ej. 41 a 45)
============================================================

41. Dada `lista = [10, 20, 30, 40, 50]`, usá len() para
    mostrar cuántos elementos tiene.
"""
lista = [10, 20, 30, 40, 50]
cantidad = len(lista)
print(f"La lista tiene: {cantidad} elementos")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
42. Dada `vacia = []`, usá len() para mostrar su longitud.
"""
vacia = []
cantidad = len(vacia)
print(cantidad)

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
43. Dada `nombres = ['Ana', 'Luis', 'Pedro', 'María', 'Juan']`,
    mostrá la longitud de la lista y luego el último elemento
    usando len() - 1 como índice.
"""
nombres = ['Ana', 'Luis', 'Pedro', 'María', 'Juan']
longitud_nombres = len(nombres)       #! SALIDA 5
print(longitud_nombres)

ultimo_indice = len(nombres) - 1      #^ SALIDA 4 es el indice 0 1 2 3 4 --> ultimo indice
print(ultimo_indice)                  #~ Imprime 4 (el índice)

# 👇 Usar print para observar que el índice accede al elemento
print(nombres[ultimo_indice])         #& Imprime "Juan" (el elemento)

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
#^ APLICAMOS OTROS VALORES PARA len:

nombres = ['Ana', 'Luis', 'Pedro', 'María', 'Juan']

penultimo = nombres[len(nombres) - 2]
print(penultimo)  # María

antepenultimo = nombres[len(nombres) - 3]
print(antepenultimo)  # Pedro

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
44. Dada `nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`, usá len()
    para mostrar cuántos elementos hay y luego calculá el
    índice del medio con len(nums) // 2. Mostrá el elemento
    de ese índice.
"""
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 1. Mostrar cuántos elementos hay
cantidad_elem = len(nums)
print(f"La cantidad de elementos es: {cantidad_elem}")

# 2. Calcular el índice del medio
indice_medio = cantidad_elem // 2
print(f"El índice del medio es: {indice_medio}")

# 3. Mostrar el elemento que está en ese índice
elemento_del_medio = nums[indice_medio]
print(f"El elemento en el medio es: {elemento_del_medio}")
#! (Nota: Como el índice empieza en 0, el índice 5 
#! corresponde al sexto elemento de la lista, que es el número 6).
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
45. Empezá con `lista = ['a', 'b', 'c']`. Agregá 3 elementos
    más con append() (los que quieras). Después usá len() para
    mostrar la longitud final.
"""
lista = ['a', 'b', 'c']
lista.append("d")
lista.append("e")
lista.append("f")
cantidad_elem = len(lista)
print(f"La cantidad de elementos es de: {cantidad_elem} y la nueva lista es: {lista}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
