"""
#! 📚 Teoría: ¿Qué hace sort()?

lista = [3, 1, 4, 1, 5]
lista.sort()              # [1, 1, 3, 4, 5] #* Ordenar con sort (modifica la lista original) 
lista.sort(reverse=True)  # [5, 4, 3, 1, 1] #* Ordena de mayor a menor
"""

"""
============================================================
  BLOQUE 7 — sort() : ordenar la lista original  (ej. 31 a 35)
============================================================
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
31. Dada `nums = [5, 2, 8, 1, 9, 3]`, ordenala de menor a
    mayor con .sort(). Mostrá la lista.
"""
nums = [5, 2, 8, 1, 9, 3]
nums.sort()
print(f"La lista ordenada con sort es: {nums}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
32. Dada `nums = [5, 2, 8, 1, 9, 3]`, ordenala de mayor a
    menor con .sort(reverse=True). Mostrá la lista.
"""
nums = [5, 2, 8, 1, 9, 3]
nums.sort(reverse=True) #!reverse=True invierte ese orden (MAYOR → A MENOR)
print(f"La lista nums ahora ordenada es: {nums}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
33. Dada `palabras = ['banana', 'manzana', 'pera', 'uva']`,
    ordenala alfabéticamente con .sort(). Mostrá la lista.
"""
palabras = ['banana', 'manzana', 'pera', 'uva']
palabras.sort()
print(f"La lista palabras ordenada alfabeticamente es: {palabras}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
34. Dada `palabras = ['banana', 'manzana', 'pera', 'uva']`,
    ordenala en orden alfabético INVERSO con .sort() y el
    parámetro adecuado. Mostrá la lista.
"""
palabras = ['banana', 'manzana', 'pera', 'uva']
palabras.sort(reverse=True) #!reverse=True invierte ese orden (Z → A)
print(f"La lista ahora es: {palabras}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
35. Dada `nums = [3, 1, 4, 1, 5, 9, 2, 6]`, ordenala con
    .sort() y luego invertila con .reverse(). Mostrá la lista
    final (debe quedar ordenada de mayor a menor).
"""
nums = [3, 1, 4, 1, 5, 9, 2, 6]
nums.sort()
nums.sort(reverse=True)
print(f"La lista nums ordenada de mayor a menor, es: {nums}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

