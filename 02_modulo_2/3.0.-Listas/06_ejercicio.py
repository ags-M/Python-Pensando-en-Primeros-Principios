# ============================================
# BLOQUE 6 de 8 — FILTRADO CON IF
# ============================================
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 26 ---
# Dada `numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` creá una nueva lista
# llamada `pares` que contenga solo los números pares.
# (Usá un for + if + append)

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = []
for n in numeros:
    if n % 2 == 0:
        pares.append(n)
print(f"La lista de pares es: {pares}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
    

# --- EJERCICIO 27 ---
# Dada `palabras = ["hola", "adios", "python", "java", "algo"]` creá una
# nueva lista con las palabras que empiezan con "a" usando startswith().

palabras = ["hola", "adios", "python", "java", "algo"]
con_a = []                          # ← lista vacía (patrón conocido)
for p in palabras:
    if p.startswith("a"):
        con_a.append(p)             # ← guardo en la lista
print(f"Palabras que empiezan con 'a': {con_a}") # Salida: ['adios', 'algo']

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 28 ---
# Dada `temperaturas = [22, 25, 18, 30, 15, 28, 20]` creá una nueva lista
# con las temperaturas mayores a 24.

temperaturas = [22, 25, 18, 30, 15, 28, 20]
t_mayores = []
for t in temperaturas:
    if t > 24:
        t_mayores.append(t)
print(f"Las temperaturas mayores a 24 °C son: {t_mayores}")
        
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 29 ---
# Dada `numeros = [5, -3, 10, -7, 0, 8, -2]` creá una nueva lista
# solo con los números positivos (mayores que 0).
#--------------------------------------------

numeros = [5, -3, 10, -7, 0, 8, -2]
num_positivos = []
for p in numeros:
    if p > 0:
        num_positivos.append(p)
print(f"La lista de numeros positivos es: {num_positivos}")

print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 30 ---
# Dada `nombres = ["Ana", "luis", "SOFIA", "Carlos", "maria"]` creá una
# nueva lista con todos los nombres en minúsculas.

nombres = ["Ana", "luis", "SOFIA", "Carlos", "maria"]
n_minus = []
for n in nombres:
    n_minus.append(n.lower()) #! ← transformo todos, sin if
print(n_minus) #* Salida: ['ana', 'luis', 'sofia', 'carlos', 'maria']

"""
💡 Diferencia clave:
#* Filtrar → quedarse con algunos elementos (usa if con condición real)
#! Transformar → modificar todos los elementos (no usa if, solo aplica el método)

"""

#--------------------------------------------
print("-" * 50)
#--------------------------------------------


#* 📘 Refuerzo General — Ejercicios Integradores

# ============================================
# BLOQUE 6 de 8 — TUPLAS
# ============================================


# --- EJERCICIO 26 ---
# Creá una tupla `coordenadas` con los valores (10, 20, 30).
# Imprimí el segundo elemento.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 27 ---
# Dada `t = (1, 2, 3, 4, 5, 6, 7, 8)`
# usá slicing para obtener la sub-tupla (3, 4, 5).
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 28 ---
# Dada `t = (1, 2, 2, 3, 2, 4)` contá cuántas veces aparece el 2
# usando count().
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 29 ---
# Desempaquetá la tupla (10, 20, 30) en tres variables `a`, `b`, `c`.
# Imprimí las tres variables.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 30 ---
# Dada `t = (1, 2, 3)` y `t2 = (4, 5, 6)`
# concatená ambas tuplas en una nueva tupla `t3` e imprimila.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------