"""
============================================================
  BLOQUE 2 — Slicing: obtener sublistas  (ej. 6 a 10)
============================================================
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
6. Dada `letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g']`,
   obtené con slicing la sublista ['b', 'c', 'd'] (índices
   1, 2 y 3). Mostrá el resultado.
"""
letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
print(f"La sublista es:  🏆 {letras[1:4]}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
7. Con la misma lista `letras`, obtené:
   a) Los primeros 3 elementos.
   b) Los últimos 3 elementos.
   c) Todos los elementos excepto el primero y el último.
"""
letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
print(f"Los 3 primeros elementos son: {letras[0:3]}")
print(f"Los 3 ultimos elementos son: {letras[4::]}")
print(f"Todos lo elementos excepto el primero y el ultimo: {letras[1:6]}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
8. Dada `nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`, obtené
   con slicing:
   a) Los elementos de índice par (0, 2, 4, 6, 8).
   b) Los elementos de índice impar (1, 3, 5, 7, 9).
   c) La lista completa invertida.
"""
nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"Los elementos de indice par son: {nums[::2]}")
print(f"Los elementos de indice impar son: {nums[1::2]}")
print(f"La lista completa invertida es: {nums[::-1]}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
9. Dada `temps = [36.5, 37.0, 36.8, 37.2, 36.9, 37.1, 36.7]`,
   obtené con slicing las primeras 4 temperaturas y las
   últimas 3. Guardá cada resultado en una variable distinta
   y mostrá ambas.
"""
temps = [36.5, 37.0, 36.8, 37.2, 36.9, 37.1, 36.7]
temp_1ras_4 = temps[:4:]
temp_ult_3 = temps[4::]
print(f"Los slicing de las primeras 4 temp son: {temp_1ras_4} y de las ultimas 3 son {temp_ult_3}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
10. Dada `palabras = ['hola', 'mundo', 'desde', 'python',
    'con', 'listas']`, obtené con slicing:
    a) Las primeras 2 palabras.
    b) Las palabras desde 'desde' hasta el final.
    c) La lista invertida.

"""
palabras = ['hola', 'mundo', 'desde', 'python', 'con', 'listas']
print(f"Las primeras 2 palabras son: {palabras[:2:]}")
print(f"Las palabras desde 'desde' hasta el final, son : {palabras[2::]}")
print(f"La lista invertida, es: {palabras[::-1]}") 


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 


