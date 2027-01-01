# ============================================
# BLOQUE 1 de 8 — CREACIÓN Y ACCESO BÁSICO
# ============================================
"""
# --- EJERCICIO 1 ---
# Creá una lista llamada `frutas` con los valores "manzana", "banana", "cereza".
# Imprimila completa.
"""
frutas = ["manzana", "banana", "cereza"]
print(f"Las frutas son: {frutas}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 2 ---
# Creá una lista `numeros` con los valores 10, 20, 30, 40, 50.
# Imprimí el primer elemento y el último elemento por separado.

numeros = [10, 20, 30, 40, 50]
primero = numeros[0]
ultimo = numeros[-1]
print(f"El primer elemento es: {primero}")
print(f"El ultimo elemento es: {ultimo}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 3 ---
# Dada `edades = [25, 30, 35, 40, 45]` imprimí el elemento del índice 2.
edades = [25, 30, 35, 40, 45]
indice2 = edades[2]
print(f"La edad del indice 2 es: {indice2}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 4 ---
# Dada `letras = ["a", "b", "c", "d", "e"]` imprimí el último elemento
# usando índice negativo.

letras = ["a", "b", "c", "d", "e"]
ultimo = letras[-1]
print(f"El ultimo elemento es: {ultimo}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 5 ---
# Dada `mixta = [1, "hola", 3.14, True]` imprimí cada elemento con su tipo
# usando un for.

mixta = [1, "hola", 3.14, True]
for m in mixta:
    print(f"Cada elemento con su tipo es: {m} {type(m)}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#* 📘 Refuerzo General — Ejercicios Integradores
# ============================================
#! BLOQUE 1 de 8 — LISTAS + STRINGS BÁSICOS
# ============================================


# --- EJERCICIO 1 ---
# Creá una lista `nombres` con 4 nombres cualesquiera.
# Imprimí el primer nombre y el último usando índices.
#--------------------------------------------
nombres = ["alejandro", "antonio", "anabel", "margarita", "carmen"]
primero = nombres[0]
ultimo = nombres[-1]
print(f"El primero es: {primero} y el ultimo es: {ultimo}")


print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 2 ---
# Dada `palabra = "python"` imprimí la longitud del string
# y el primer carácter por separado.
palabra = "python"
longitud = len(palabra)
primer_caracter = palabra[0]

print(f"La longitud es: {longitud}")
print(f"El primer carácter es: {primer_caracter}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 3 ---
# Dada `lista = [10, 20, 30, 40, 50]` agregá el número 60 al final
# usando append() e imprimí la lista.

lista = [10, 20, 30, 40, 50]
lista.append(60)
print(f"La lista nueva es: {lista}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 4 ---
# Dada `frase = "hola mundo"` convertila a mayúsculas
# e imprimí el resultado.

frase = "hola mundo"
a_mayusculas = frase.upper()
print(a_mayusculas)


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 5 ---
# Dada `letras = ["a", "b", "c", "d"]` uní los elementos
# en un solo string separado por guiones usando "-".join().

"""
🎯 ¿Qué hace join()?

join() toma una lista de strings y los une en un solo string, usando el separador que uno elija.

🔑 La sintaxis (muy importante)
"separador".join(lista)

"""

letras = ["a", "b", "c", "d"]
resultado = "-".join(letras)
print(resultado) #! Salida: "a-b-c-d"


#--------------------------------------------
print("-" * 50)
#--------------------------------------------