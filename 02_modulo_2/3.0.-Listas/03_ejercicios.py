# ============================================
# BLOQUE 3 de 8 — ORDENAR, INVERTIR Y CONSULTAR
# ============================================
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 11 ---
# Dada `numeros = [5, 2, 8, 1, 9, 3]` ordenala de menor a mayor usando sort().
# Imprimí la lista resultante.

numeros = [5, 2, 8, 1, 9, 3]
numeros.sort()
print(numeros)


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 12 ---
# Dada `numeros = [5, 2, 8, 1, 9, 3]` ordenala de mayor a menor usando sort(reverse=True).
# Imprimí la lista resultante.

numeros = [5, 2, 8, 1, 9, 3]
numeros.sort(reverse=True) #!  ordena de mayor a menor
print(numeros)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 13 ---
# Dada `letras = ["c", "a", "b", "e", "d"]` invertí el orden usando reverse().
# Imprimí la lista resultante.

letras = ["c", "a", "b", "e", "d"]
letras.reverse() #! solo invierte pero no la ordena
print(letras)


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 14 ---
# Dada `lista = [1, 2, 2, 3, 2, 4, 2]` contá cuántas veces aparece el número 2
# usando count().

lista = [1, 2, 2, 3, 2, 4, 2]
print(f"la cantidad del elemento (2) en la lista es de: {lista.count(2)}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 15 ---
# Dada `nombres = ["Ana", "Luis", "Sofía", "Carlos"]` encontrá el índice
# donde aparece "Sofía" usando index().

nombres = ["Ana", "Luis", "Sofía", "Carlos"]
print(f"El indice que pertenece a Sofia es el: {nombres.index("Sofía")}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#* 📘 Refuerzo General — Ejercicios Integradores

# ============================================
#! BLOQUE 3 de 8 — SLICING
# ============================================

# --- EJERCICIO 11 ---
# Dada `numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`
# obtené una sublista con los elementos del índice 3 al 7 (sin incluir el 7).

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
sublista = numeros[3:7]
print(f"La sublista es: {sublista}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 12 ---
# Dada `palabra = "programacion"` obtené los primeros 4 caracteres
# usando slicing.

palabra = "programacion"
rebanada = palabra[:4]
print(rebanada)


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 13 ---
# Dada `numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`
# obtené los elementos en posiciones impares (índices 1, 3, 5, 7, 9)
# usando slicing con step.

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
resultado = numeros[1::2]
print(resultado)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 14 ---
# Dada `palabra = "murcielago"` invertí el string usando slicing.

palabra = "murcielago"
inv = palabra[::-1]
print(inv)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 15 ---
# Dada `numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`
# obtené los últimos 3 elementos usando slicing con índices negativos.

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
ultimos_tres = numeros[-3:]
print(ultimos_tres) #! Salida: [7, 8, 9]

#--------------------------------------------
print("-" * 50)
#--------------------------------------------