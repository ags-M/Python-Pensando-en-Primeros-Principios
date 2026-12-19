"""
============================================================
  BLOQUE 1 — Indexado: acceder a elementos  (ej. 1 a 5)
============================================================
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
1. Dada `frutas = ['manzana', 'banana', 'pera', 'uva', 'naranja']`,
   mostrá el primer elemento usando índice 0.
"""
frutas = ['manzana', 'banana', 'pera', 'uva', 'naranja']
print(f"El primer elemento de la lista es:'{frutas[0]}'")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
2. Con la misma lista `frutas`, mostrá el tercer elemento
   usando índice 2.
"""
frutas = ['manzana', 'banana', 'pera', 'uva', 'naranja']
print(f"El tercer elemento de la lista es:'{frutas[2]}'")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
3. Con la misma lista `frutas`, mostrá el último elemento
   usando índice negativo (-1)
"""
frutas = ['manzana', 'banana', 'pera', 'uva', 'naranja']
print(f"El ultimo elemento de la lista es:'{frutas[-1]}'")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
4. Con la misma lista `frutas`, mostrá el anteúltimo elemento
   usando índice negativo (-2).
"""
frutas = ['manzana', 'banana', 'pera', 'uva', 'naranja']
print(f"El ante ultimo elemento de la lista es:'{frutas[-2]}'")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
5. Dada `nums = [10, 20, 30, 40, 50, 60, 70]`, mostrá:
   a) El primer elemento.
   b) El elemento del medio (pista: len(nums) // 2).
   c) El último elemento con índice negativo.
"""
nums = [10, 20, 30, 40, 50, 60, 70]


print(f"El primer elemento de la lista es:'{nums[0]}'")
indice_medio = len(nums) // 2
print(f"El indice del medio es: {indice_medio} siendo el elemento: {nums[indice_medio]}")
print(f"El ultimo elemento de la lista es: {nums[-1]}")


#--------------------------------------------
print("-" * 30)
#--------------------------------------------