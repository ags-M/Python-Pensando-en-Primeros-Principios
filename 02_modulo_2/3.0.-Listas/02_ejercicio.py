# ============================================
# BLOQUE 2 de 8 — MÉTODOS BÁSICOS
# ============================================
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 6 ---
# Dada `lista = [1, 2, 3]` agregá el número 4 al final usando append().
# Imprimí la lista resultante.

lista = [1, 2, 3]
resultante = lista.append(4)   # append modifica 'lista' pero devuelve None con el print
print(resultante)              # → None
print(lista)                   # → [1, 2, 3, 4]  ← la lista SÍ cambió

"""
#!TEORICO:
🎯 El concepto: métodos "in-place" que devuelven None
append() modifica la lista original directamente (in-place) y NO devuelve nada (devuelve None).
"""
#* ✅ Solución correcta

lista = [1, 2, 3]
lista.append(4)   #! modifico la lista directamente
print(f"La lista resultante es: {lista}")
"""
📋 Regla de oro para recordar
Estos métodos modifican la lista in-place y devuelven None:

append()
insert()
remove()
pop() ← OJO: pop() SÍ devuelve el elemento eliminado (es la excepción)
sort()
reverse()
clear()
extend()

Si necesitás la lista modificada, imprimí la lista, no el resultado del método.

"""

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 7 ---
# Dada `lista = [1, 2, 4, 5]` insertá el número 3 en la posición 2 usando insert().
# Imprimí la lista resultante.
lista = [1, 2, 4, 5]
lista.insert(2, 3)
print(f"La lista resultante es: {lista}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 8 ---
# Dada `lista = ["a", "b", "c", "d"]` eliminá el elemento "c" usando remove().
# Imprimí la lista resultante.

lista = ["a", "b", "c", "d", "c", "a", "c"]
lista.remove("c") #*(elimina solo la primera aparición del valor)
print(f"La lista resultante es: {lista}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 9 ---
# Dada `lista = [10, 20, 30, 40, 50]` eliminá el último elemento usando pop()
# y guardalo en una variable `ultimo`. Imprimí la lista y el valor de `ultimo`.

lista = [10, 20, 30, 40, 50]
ultimo = lista.pop()  #* ← atrapá lo que devuelve pop()
print(f"La lista resultante es: {lista}")
print(f"El elemento eliminado es: {ultimo}")  #* ← imprimí la variable ultimo


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 10 ---
# Dada `lista = [10, 20, 30, 40, 50]` eliminá el elemento del índice 1 usando pop(1).
# Imprimí la lista resultante.

lista = [10, 20, 30, 40, 50]
indice_1 = lista.pop(1)
print(f"La lista resultante es: {lista}")
print(f"El indice 1 eliminado de la lista es: {indice_1}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#* 📘 Refuerzo General — Ejercicios Integradores

# ============================================
# BLOQUE 2 de 8 — MÉTODOS DE LISTA + STRING
# ============================================


# --- EJERCICIO 6 ---
# Dada `lista = [5, 2, 8, 1, 9, 3]` ordenala de menor a mayor
# e imprimí el resultado.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 7 ---
# Dada `texto = "   Hola Mundo   "` quitale los espacios
# del inicio y final, y luego capitalizalo.
# Imprimí el resultado.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 8 ---
# Dada `lista = [1, 2, 2, 3, 2, 4]` contá cuántas veces aparece el 2
# e imprimí el resultado.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 9 ---
# Dada `frase = "python es genial"` dividila en palabras
# usando split() e imprimí la lista resultante.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 10 ---
# Dada `lista = ["Ana", "Luis", "Sofía", "Carlos"]`
# encontrá el índice donde aparece "Sofía" usando index()
# e imprimí el resultado.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------