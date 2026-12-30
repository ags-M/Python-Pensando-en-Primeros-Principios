# ============================================
# BLOQUE 5 de 8 — RECORRIDO CON FOR
# ============================================

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 21 ---
# Dada `` imprimí cada nombre
# en una línea usando un for.

nombres = ["Ana", "Luis", "Sofía"]
for n in nombres:
    print(n)
    
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 22 ---
# Dada `numeros = [10, 20, 30, 40]` 
# imprimí cada número multiplicado por 2.

numeros = [10, 20, 30, 40]
for n in numeros:
    print(n * 2)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------


# --- EJERCICIO 23 ---
# Dada `palabras = ("python", "es", "genial")` (tupla) imprimí cada palabra
# junto con su longitud, usando f-string.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

palabras = ("python", "es", "genial")
for p in palabras:
    print(f"{p} tiene {len(p)} caracteres")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 24 ---
# Dada `numeros = [1, 2, 3, 4, 5]` calculá la suma de todos los elementos
# usando un for con acumulador.
suma = 0
numeros = [1, 2, 3, 4, 5]
for n in numeros:
    suma += n
print(f"La suma de los elementos de la lista numeros es de: {suma}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------


# --- EJERCICIO 25 ---
# Dada `numeros = [5, 12, 8, 20, 3]` contá cuántos números son mayores a 10
# usando un for con contador.

numeros = [5, 12, 8, 20, 3]

contador = 0          # cuenta cuántos hay
mayores = []          # guarda cuáles son

for n in numeros:
    if n > 10:
        contador += 1
        mayores.append(n)     # ← agrego el número a la lista

print(f"La cantidad es de: {contador}")
print(f"Los números son: {mayores}")

#!-------------------------------------------
"""
Usando otros criterios:

"""

mayores = []
for n in numeros:
    if n > 10:
        mayores.append(n)
print(f"Para saber usando append los mayores son: {mayores}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#* Una vez que tenés la lista mayores, podés hacer muchas cosas con ella:

print(f"Usando lista mayores otra manera de contar es: {len(mayores)}") #! cantidad (reemplaza al contador)
print(sum(mayores))       # suma de los números → 32
print(max(mayores))       # el más grande → 20

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
