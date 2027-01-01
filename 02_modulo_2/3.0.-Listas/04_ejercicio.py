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

#* 📘 Refuerzo General — Ejercicios Integradores

# ============================================
# BLOQUE 4 de 8 — BUCLES FOR
# ============================================

# --- EJERCICIO 16 ---
# Dada `numeros = [10, 20, 30, 40, 50]` imprimí cada número
# multiplicado por 3 usando un for.

numeros = [10, 20, 30, 40, 50]
n_nueva = []
for n in numeros:
        n_nueva.append(n*3)
print(n_nueva)
        

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 17 ---
# Dada `palabras = ("python", "es", "genial")` (tupla)
# imprimí cada palabra junto con su longitud usando f-string.

palabras = ("python", "es", "genial")
for palabra in palabras:
    len(palabra)
    print(f"La palabra: '{palabra}' tiene una longuitud igual a: {len(palabra)} caracteres")



#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 18 ---
# Dada `numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`
# calculá la suma de todos usando un for con acumulador.
# (Fuera del for, imprimí el total.)

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
acumulador = 0
for n in numeros:
    acumulador += n
print(f"La suma de los numeros es igual a: {acumulador}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 19 ---
# Dada `palabra = "python"` imprimí cada carácter en una línea
# usando un for.

palabra = "python"
for letra in palabra:
    print(f"Cada letra es: {letra}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 20 ---
# Dada `numeros = [5, 12, 8, 20, 3, 15, 7]`
# contá cuántos números son mayores a 10 usando un for con contador.
# (Fuera del for, imprimí la cantidad.)

numeros = [5, 12, 8, 20, 3, 15, 7]
i = 0
for n in numeros:
    if n > 10:
        i += 1
print(F"La cantidad de numeros mayores a 10 es: {i}")      


#--------------------------------------------
print("-" * 50)
#--------------------------------------------