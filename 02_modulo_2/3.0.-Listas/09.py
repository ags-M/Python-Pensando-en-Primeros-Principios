
"""
============================================================
  BLOQUE 8 — reverse() : invertir el orden  (ej. 36 a 40)
============================================================

36. Dada `lista = [1, 2, 3, 4, 5]`, usá .reverse() para
    invertir el orden. Mostrá la lista.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
37. Dada `palabras = ['hola', 'mundo', 'python']`, usá
    .reverse() para invertirla. Mostrá la lista.
"""
palabras = ['hola', 'mundo', 'python']
palabras.reverse()
print(f"Estoy usando reverse y la lista palabras quedo asi: {palabras}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
38. Dada `nums = [10, 20, 30, 40, 50]`, usá .reverse() dos
    veces seguidas. Mostrá la lista. ¿Qué pasó? Anotalo en
    un comentario.
"""
nums = [10, 20, 30, 40, 50]
nums.reverse() 
nums.reverse() #! aplique dos veces reverse y me da la lista original
print(f"use dos veces reverse y la lista nums quedo asi: {nums}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
39. Dada `letras = ['f', 'b', 'c', 'd','a', 'e']`, primero
    ordenala con .sort() y luego invertila con .reverse().
    Mostrá la lista final.
"""
letras = ['f', 'b', 'c', 'd','a', 'e']
letras.sort() #~ Ordena la lista
print(letras)
letras.reverse() #~ Invierte el orden de la lista
print(letras)

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
40. Dada `nums = [3, 1, 4, 1, 5, 9, 2, 6]`, usá .reverse()
    SIN ordenar antes. Mostrá la lista. ¿En qué se diferencia
    de ordenar de mayor a menor? Anotalo en un comentario.
"""
nums = [3, 1, 4, 1, 5, 9, 2, 6]
nums.reverse() #^ REVERSE NO ORDENA LA LISTA "solo la invierte"
print(nums)

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 