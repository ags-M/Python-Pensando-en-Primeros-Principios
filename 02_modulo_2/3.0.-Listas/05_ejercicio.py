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

#* 📘 Refuerzo General — Ejercicios Integradores

# ============================================
#! BLOQUE 5 de 8 — FILTRADO CON IF
# ============================================


# --- EJERCICIO 21 ---
# Dada `numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`
# creá una nueva lista llamada `impares` que contenga solo los impares.
# (Usá for + if + append)

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
impares = []
for n in numeros:
    if n % 2 != 0:
        impares.append(n)
print(f"La lista de impares es: {impares}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 22 ---
# Dada `palabras = ["hola", "adios", "python", "algo", "mundo"]`
# creá una nueva lista con las palabras que tienen más de 4 letras.

palabras = ["hola", "adios", "python", "algo", "mundo"]
mas_4 = []
for palabra in palabras:
    if len(palabra) > 4:
        mas_4.append(palabra)
print(f"La lista con palabras de mas de 4 letras es: {mas_4}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 23 ---
# Dada `temperaturas = (22, 25, 18, 30, 15, 28, 20)` (tupla)
# creá una nueva lista con las temperaturas menores o iguales a 22.

temperaturas = (22, 25, 18, 30, 15, 28, 20)
t_menores = []
for t in temperaturas:
    if t <= 22:
        t_menores.append(t)
print(f"La lista de t°C menores a 22 es: {t_menores}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 24 ---
# Dada `texto = "abc123def456"` creá una nueva lista
# solo con los caracteres que son dígitos (usá isdigit()).

texto = "abc123def456"
digitos = []

for caracter in texto:
    print(f"Carácter: '{caracter}' → isdigit() = {caracter.isdigit()}")
    if caracter.isdigit():
        digitos.append(caracter)

print(f"\nResultado final: {digitos}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 25 ---
# Dada `nombres = ["Ana", "luis", "SOFIA", "Carlos", "maria"]`
# creá una nueva lista con los nombres que empiezan con vocal.
# (Pista: usá lower() y startswith() con una tupla de vocales.)

# --- EJERCICIO 25 ---
# Dada `nombres = ["Ana", "luis", "SOFIA", "Carlos", "maria"]`
# creá una nueva lista con los nombres que empiezan con vocal.

nombres = ["Ana", "luis", "SOFIA", "Carlos", "maria"]

#! Paso 1: tupla con las 5 vocales (en minúscula)
vocales = ("a", "e", "i", "o", "u")

#! Paso 2: lista vacía donde guardo los que cumplen
con_vocal = []

#! Paso 3: recorro cada nombre
for nombre in nombres:
    #* Paso 4: convierto a minúscula para comparar sin importar el caso
    nombre_minus = nombre.lower()
    
    #* Paso 5: verifico si empieza con alguna vocal
    if nombre_minus.startswith(vocales):
        #* Paso 6: si cumple, lo agrego a la lista resultado
        con_vocal.append(nombre_minus)

# Paso 7: imprimo el resultado (FUERA del for)
print(f"Nombres que empiezan con vocal: {con_vocal}")



#--------------------------------------------
print("-" * 50)
#--------------------------------------------
