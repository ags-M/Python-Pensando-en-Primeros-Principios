# ============================================
# BLOQUE 4 de 8 — SLICING
# ============================================
"""
💡 Recordatorio de slicing: la sintaxis es [inicio:fin:step]
inicio → índice donde empezás (incluido)
fin → índice donde terminás (excluido, no se incluye)
step → de cuántos en cuántos saltás (por defecto es 1)

💡 Dato extra: el slicing es una de las herramientas más poderosas de Python. 
Se usa muchísimo en strings, tuplas, y más adelante con librerías como NumPy y Pandas. 

"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 16 ---
# Dada `numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]` obtené una sublista
# con los elementos del índice 2 al 5 (sin incluir el 5).

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
sublista = numeros[2:5]
print(sublista)


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 17 ---
# Con la misma lista, obtené los primeros 4 elementos.

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
sublista = numeros[:4]
print(sublista)


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 18 ---
# Con la misma lista, obtené desde el índice 6 hasta el final.

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
sublista = numeros[6:]
print(sublista)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 19 ---
# Con la misma lista, obtené los elementos en posiciones pares
# (índices 0, 2, 4, 6, 8) usando slicing con step.
#--------------------------------------------
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
sublista = numeros[::2]
print(sublista)



print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 20 ---
# Con la misma lista, invertí el orden usando slicing.

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
sublista = numeros[::-1]
print(sublista)


#--------------------------------------------
print("-" * 50)
#--------------------------------------------