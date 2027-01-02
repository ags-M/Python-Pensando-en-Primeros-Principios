
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

"""
* BLOQUE 1: INICIAL TUPLA
Objetivo: crear, acceder, contar, indexar.
"""

# --- EJERCICIO 1 ---
# Crea una tupla llamada `vocales` con las 5 vocales en orden.
# Imprimila.

vocales = ("a", "e", "i", "o", "u")
print(f"Las vocales son: {vocales}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------


# --- EJERCICIO 2 ---
# Crea una tupla `numeros` con los valores 10, 20, 30, 40, 50.
# Imprimí el tipo con type().

numeros = (10, 20, 30, 40, 50)
print(f"El tipo de numeros es: {type(numeros)}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 3 ---
# Crea una tupla vacía llamada `vacia` e imprimila junto con su longitud.

vacia = ()
print(f"La tupla vacía {vacia} tiene una longitud: {len(vacia)}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 4 ---
# Crea una tupla con UN SOLO elemento: el número 7.
# Imprimila y su tipo (para verificar que es tupla, no int).

tupla = (7,) #! OJO: la coma es obligatoria
print(f"La variable tupla cuyo valor es: {tupla} pertenece a una: {type(tupla)}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 5 ---
# Dada la tupla `dias = ("lun", "mar", "mié", "jue", "vie", "sáb", "dom")`
# imprimí el primer y el último elemento usando índices positivos y negativos.
dias = ("lun", "mar", "mié", "jue", "vie", "sáb", "dom")
dia1 = dias[0]
dia7 = dias[-1]
print(f"El primer dia es: {dia1} y el ultimo día es: {dia7}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 6 ---
# Dada `t = (100, 200, 300, 400, 500)` imprimí el elemento del índice 2.
t = (100, 200, 300, 400, 500)
t2 = t[2]
print(f"El indice 2 es: {t2}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 7 ---
# Dada `t = (1, 2, 3, 4, 5, 6, 7, 8)` usá slicing para obtener (3, 4, 5).

t = (1, 2, 3, 4, 5, 6, 7, 8)
slicing = t[2:5]
print(f"La rebanada es igual a: {slicing}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 8 ---
# Dada la misma tupla, obtené los últimos 3 elementos con slicing negativo.
t = (1, 2, 3, 4, 5, 6, 7, 8)
t_ult = t[-3:]
print(f"Los tres últimos son: {t_ult}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 9 ---
# Dada `t = (1, 2, 3, 4, 5, 6, 7, 8)` obtené los elementos en posiciones pares (índices 0,2,4,6)
# usando slicing con step.

t = (1, 2, 3, 4, 5, 6, 7, 8)
pares = t[1::2] 
print(f"Los elementos de la tupla pares son: {pares}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 10 ---
# Invertí la tupla `t` usando slicing.

t = (1, 2, 3, 4, 5, 6, 7, 8)
inv = t[::-1]
print(f"La tupla invertida es: {inv}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 11 ---
# Contá cuántas veces aparece el número 2 en (1, 2, 2, 3, 2, 4).

tupla = (1, 2, 2, 3, 2, 4)
num = tupla.count(2)
print(f"El numero 2 aparece en la tupla: {num} veces")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------


# --- EJERCICIO 12 ---
# Obtené el índice de la primera aparición de la letra "a" en
# ("b", "a", "n", "a", "n", "a").

tupla = ("b", "a", "n", "a", "n", "a")
indice_a = tupla.index("a")
print(f"En la tupla el indice de 'a' es: {indice_a}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 13 ---
# Verificá si el valor 5 pertenece a la tupla (1, 2, 3, 4). Imprimí True o False.

tupla = (1, 2, 3, 4)
print(f"El numero cinco esta en tupla?: {5 in tupla}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 14 ---
# Concatená las tuplas (1, 2) y (3, 4) en una nueva tupla `t3`. Imprimila.

tupla1 = (1, 2)
tupla2 = (3, 4)
tupla_c = tupla1 + tupla2
print(f"La tupla concatenada es: {tupla_c}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 15 ---
# Repetí la tupla ("x",) tres veces. Imprimí el resultado.
tupla = ("x",)
tupla_r = tupla * 3
print(f"La tupla repetida es: {tupla_r}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 16 ---
# Convertí la lista [10, 20, 30] en tupla. Imprimí tipo y contenido.

lista = [10, 20, 30]
t = tuple(lista)
print(f"La lista en tupla es: t = {t} y es del tipo: {type(t)}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 17 ---
# Convertí la tupla (1, 2, 3) en lista. Imprimí tipo y contenido.

tupla = (1, 2, 3)
lista = list(tupla)
print(f"La tupla convertida en lista es: lista = {lista} y es del tipo: {type(lista)}")



#--------------------------------------------
print("-" * 50)
#--------------------------------------------


# --- EJERCICIO 18 ---
# Creá una tupla a partir del string "python". Imprimila.

palabra = "python"
tupla = tuple(palabra)
print(tupla)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 19 ---
# Creá una tupla con elementos de tipos mezclados: 1, "hola", 3.14, True.
# Imprimila.
tupla = (1, "hola", 3.14, True)
print(f"La tupla es: {tupla}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 20 ---
# Dada `t = (5, 5, 5, 5, 5)` imprimí cuántos 5 hay y en qué índice aparece el primero.

t = (5, 5, 5, 5, 5)
t5 = t.count(5)
t5i = t.index(5)
print(f"En la tupla el cinco aparece: {t5} veces, y el primer indice esta en el numero: {t5i} ")



#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# ============================================
#* BLOQUE 1: INICIAL — STRINGS
# Objetivo: crear, indexar, slice básico,
# métodos simples, f-strings básicas.
# ============================================

# --- EJERCICIO 1 ---
# Creá un string `saludo` con el valor "Hola mundo" e imprimilo.
saludo = "Hola mundo"
print(saludo)

# --- EJERCICIO 2 ---
# Imprimí la longitud del string `saludo` usando len().


# --- EJERCICIO 3 ---
# Dado `s = "python"` imprimí el primer y el último carácter usando índices.


# --- EJERCICIO 4 ---
# Dado `s = "programación"` imprimí el carácter del índice 5.


# --- EJERCICIO 5 ---
# Dado `s = "abcdefgh"` usá slicing para obtener "cde".


# --- EJERCICIO 6 ---
# Con la misma `s`, obtené los primeros 3 caracteres.


# --- EJERCICIO 7 ---
# Con la misma `s`, obtené desde el índice 4 hasta el final.


# --- EJERCICIO 8 ---
# Invertí el string "Hola" usando slicing.


# --- EJERCICIO 9 ---
# Convertí "hola mundo" a mayúsculas y luego a minúsculas.
# Imprimí ambos resultados.


# --- EJERCICIO 10 ---
# Capitalizá el string "python es genial".


# --- EJERCICIO 11 ---
# Aplicá title() al string "maría pérez gonzález".


# --- EJERCICIO 12 ---
# Quitá los espacios al inicio y final de "   hola   ".


# --- EJERCICIO 13 ---
# Concatená "Hola" y "Mundo" con un espacio en el medio.
# Imprimí el resultado.


# --- EJERCICIO 14 ---
# Repetí "ja" 5 veces y imprimí el resultado.


# --- EJERCICIO 15 ---
# Verificá si la letra "x" está en el string "expresión".
# Imprimí True o False.


# --- EJERCICIO 16 ---
# Usá un f-string para mostrar: "Me llamo Alejandro y tengo 66 años".
# Definí las variables `nombre` y `edad` antes.


# --- EJERCICIO 17 ---
# Usá un f-string para mostrar el resultado de 15 + 27 directamente
# (sin asignar a variables).


# --- EJERCICIO 18 ---
# Recorré el string "python" con un for e imprimí cada carácter en una línea.


# --- EJERCICIO 19 ---
# Contá cuántas vocales "a" hay en "banana".


# --- EJERCICIO 20 ---
# Reemplazá todas las "a" por "o" en "banana".