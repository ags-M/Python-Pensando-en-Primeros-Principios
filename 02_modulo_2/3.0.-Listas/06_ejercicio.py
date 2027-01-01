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
#! BLOQUE 6 de 8 — TUPLAS
# ============================================
"""
💡 Recordatorio de tuplas:
Se definen con paréntesis: t = (1, 2, 3)
Son inmutables: no podés hacer t[0] = 99
Soportan: indexación, slicing, count(), index(), concatenación con +
No soportan: append, remove, sort, asignación por índice

🔒 Tuplas: qué SÍ y qué NO se puede hacer
❌ Lo que NO podés hacer (por ser inmutables)

t = (1, 2, 3)

t[0] = 99          # ❌ TypeError: no podés reasignar un elemento
t.append(4)        # ❌ AttributeError: no existe append
t.remove(2)        # ❌ AttributeError: no existe remove
t.insert(1, 99)    # ❌ AttributeError: no existe insert
t.sort()           # ❌ AttributeError: no existe sort
t.pop()            # ❌ AttributeError: no existe pop


✅ Lo que SÍ podés hacer:

Podés crear tuplas NUEVAS a partir de las existentes. 
La tupla original no se modifica, pero obtenés una nueva.
t = (1, 2, 3)

#! 1. Concatenar (crear tupla nueva)
t2 = t + (4, 5)         # → (1, 2, 3, 4, 5)

#! 2. Repetir (crear tupla nueva)
t3 = t * 2              # → (1, 2, 3, 1, 2, 3)

#! 3. Slicing (crear tupla nueva)
t4 = t[1:]              # → (2, 3)

#! 4. Convertir a lista, modificar, y volver a tupla
lista = list(t)         # → [1, 2, 3]
lista.append(4)         # → [1, 2, 3, 4]
t5 = tuple(lista)       # → (1, 2, 3, 4)

"""

# --- EJERCICIO 26 ---
# Creá una tupla `coordenadas` con los valores (10, 20, 30).
# Imprimí el segundo elemento.

coordenadas = (10, 20, 30)
print(f"El segundo elemento de la tupla es: {coordenadas[1]}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 27 ---
# Dada `t = (1, 2, 3, 4, 5, 6, 7, 8)`
# usá slicing para obtener la sub-tupla (3, 4, 5).

t = (1, 2, 3, 4, 5, 6, 7, 8)
sub_t = t[2:5]
print(f"La subtupla es: {sub_t}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 28 ---
# Dada `t = (1, 2, 2, 3, 2, 4)` contá cuántas veces aparece el 2
# usando count().

t = (1, 2, 2, 3, 2, 4)
cantidad = t.count(2)
print(f"La cantidad de apariciones es: {cantidad} veces")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 29 ---
# Desempaquetá la tupla (10, 20, 30) en tres variables `a`, `b`, `c`.
# Imprimí las tres variables.


t = (10, 20, 30)
a, b, c = t #! aca esta el teorico regla de oro

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")


"""
🎯 #! La regla de oro de la asignación en Python
Toda asignación en Python va de DERECHA a IZQUIERDA.

variable = valor
             ↑
   lo de la derecha se EVALÚA primero
   y el resultado se GUARDA en lo de la izquierda

Siempre funciona así:
#* Python evalúa lo que hay a la derecha del =
#* El resultado lo guarda en lo que hay a la izquierda

🔍 Apliquemos la regla a tus dos casos
#!Caso 1: a, b, c = t ✅ (desempaquetado)

t = (10, 20, 30)
a, b, c = t

Derecha: t → Python evalúa la tupla (10, 20, 30)
Izquierda: a, b, c → tres variables esperando valores
Resultado: Python "abre" la tupla y asigna:
a = 10
b = 20
c = 30
👉 Se llama desempaquetado (unpacking): una tupla → varias variables.

#!Caso 2: t = a, b, c ❌ (hace lo contrario)
a = 10
b = 20
c = 30
t = a, b, c

Derecha: a, b, c → Python evalúa los tres valores
Izquierda: t → una sola variable
Resultado: Python "junta" los tres valores en una tupla y la guarda en t:
t = (10, 20, 30)
👉 Se llama empaquetado (packing): varias variables → una tupla.

---------------------------------------------------------------------------
| CÓDIGO        | OPERACIÓN      | QUÉ HACE                               |
|---------------|----------------|----------------------------------------|
| a, b, c = t   | Desempaquetado | Abre una tupla en varias variables     |
| t = a, b, c   | Empaquetado    | Junta varias variables en una tupla    |
|-------------------------------------------------------------------------|

"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 30 ---
# Dada `t = (1, 2, 3)` y `t2 = (4, 5, 6)`
# concatená ambas tuplas en una nueva tupla `t3` e imprimila.

t = (1, 2, 3)
t2 = (4, 5, 6)
t3 = (t + t2)
print(f"La tupla concatenada es: {t3}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------