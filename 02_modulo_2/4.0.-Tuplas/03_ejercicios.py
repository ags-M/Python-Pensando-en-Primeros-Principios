"""
BLOQUE 2: INTERMEDIO
Objetivo: desempaquetado, tuplas anidadas, conversiones, operaciones combinadas.
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 21 ---
# Desempaquetá la tupla (10, 20, 30) en tres variables a, b, c. Imprimilas.
t = (10, 20, 30)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 22 ---
# Desempaquetá (1, 2, 3, 4, 5) de modo que `primero` tome 1 y `resto` sea una lista con el resto.
t = (1, 2, 3, 4, 5)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 23 ---
# Intercambiá los valores de dos variables `x = 10` e `y = 20` usando tuplas (sin variable auxiliar).

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 24 ---
# Dada `t = ((1, 2), (3, 4), (5, 6))` imprimí el valor 4.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------


# --- EJERCICIO 25 ---
# Dada `t = ((1, 2), (3, 4), (5, 6))` imprimí el valor 6.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------


# --- EJERCICIO 26 ---
# Dada la tupla de tuplas anterior, aplanala en una sola tupla (1,2,3,4,5,6).

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 27 ---
# Dada `t = (3, 1, 4, 1, 5, 9, 2, 6, 5)` devolvé una tupla ordenada.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 28 ---
# Dada la misma tupla, devolvé una tupla SIN repetidos (usando set).

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 29 ---
# Dada `t = (1, 2, 3, 4, 5)` calculá la suma de sus elementos.
t = (1, 2, 3, 4, 5)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 30 ---
# Calculá el máximo, mínimo y promedio de la tupla anterior.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 31 ---
# Dada `t = ("hola", "mundo", "python")` uní los elementos con un espacio usando join.
t = ("hola", "mundo", "python")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 32 ---
# Dada `t = (1, "a", 2, "b", 3, "c")` separá en dos tuplas: una con los enteros y otra con los strings.
t = (1, "a", 2, "b", 3, "c")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 33 ---
# Dada `t = (1, 2, 3, 4, 5, 6)` creá una nueva tupla con el doble de cada elemento.
t = (1, 2, 3, 4, 5, 6)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 34 ---
# Dada `t = (1, 2, 3, 4, 5, 6)` filtrá solo los pares.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------


# --- EJERCICIO 35 ---
# Dada `coords = ((1,2), (3,4), (5,6))` imprimí cada par en una línea con formato "x=.. y=..".
coords = ((1, 2), (3, 4), (5, 6))

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 36 ---
# Dada `t = (1, 2, 3)` y `t2 = (4, 5, 6)` creá una tupla con los pares (1,4), (2,5), (3,6) usando zip.
t1 = (1, 2, 3)
t2 = (4, 5, 6)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 37 ---
# Dada `t = ("a", "b", "c")` imprimí cada elemento con su índice usando enumerate.
t = ("a", "b", "c")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 38 ---
# Dada `t = (1, 2, 3, 4, 5)` creá una tupla con los cuadrados.
t = (1, 2, 3, 4, 5)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 39 ---
# Dada `t = ((1,2), (3,4), (5,6))` sumá todos los números internos en un solo valor.
t = ((1, 2), (3, 4), (5, 6))

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 40 ---
# Dada `t = (3, 1, 4, 1, 5)` devolvé una tupla con los elementos únicos manteniendo el orden original.
t = (3, 1, 4, 1, 5)


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# ============================================
# BLOQUE 3: AVANZADO — STRINGS
# Métodos encadenados, parsing, validaciones,
# slicing con step, f-strings complejas,
# multilinea, raw strings
# ============================================


# --- EJERCICIO 41 ---
# Dado un email "USUARIO@DOMINIO.COM", convertilo a minúsculas y dividilo
# en usuario y dominio. Imprimí ambos por separado.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 42 ---
# Contá cuántas palabras tiene el string "  hola   mundo    python  "
# (sin importar los espacios extra).

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 43 ---
# Dado "Juan Perez Garcia" devolvé las iniciales en mayúsculas
# separadas por punto: "J.P.G."
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 44 ---
# Invertí cada palabra de "hola mundo python" pero mantené el orden
# de las palabras. Resultado esperado: "aloh odnum nohtyp"

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 45 ---
# Dado un string con números separados por comas "10,20,30,40" calculá la suma.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 46 ---
# Escribí una función que reciba un string y devuelva True si es palíndromo
# (ignora mayúsculas y espacios). Probar con "Anita lava la tina".
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 47 ---
# Dado "abc-def-ghi-jkl" dividilo en máximo 2 partes desde la izquierda.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 48 ---
# Dado el mismo string, dividilo en máximo 2 partes desde la derecha.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 49 ---
# Dado "python" obtené los caracteres en posiciones pares con slicing.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 50 ---
# Dado "abcdefghij" obtené cada 3 caracteres empezando desde el índice 1.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 51 ---
# Dado "abcdefghij" obtené los caracteres del índice 7 al 2 (hacia atrás).

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 52 ---
# Creá un string multilinea con 3 líneas e imprimilo tal cual.
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 53 ---
# Usá un raw string para mostrar la ruta "C:\nueva\carpeta"
# sin que \n se interprete como salto de línea.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 54 ---
# Dado un string con varias líneas, contá cuántas líneas no están vacías.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 55 ---
# Escribí una función que reciba una oración y devuelva la palabra más larga.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 56 ---
# Dado "hola1mundo2python3" extraé solo las letras (sin dígitos).

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 57 ---
# Formateá una tabla simple con f-strings:
# Nombre (ancho 10, izq) | Edad (ancho 5, der) | Ciudad (ancho 12, centro)
# Datos: [("Ana", 30, "Buenos Aires"), ("Luis", 25, "Córdoba")]

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 58 ---
# Dada una lista de strings, filtrá solo los que empiezan con vocal.
# Lista: ["apple", "banana", "orange", "uva", "kiwi", "elephant"]

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 59 ---
# Escribí una función que cifre un string con cifrado César (desplazamiento n).
# Probar con "hola" y desplazamiento 3 -> "krod"

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 60 ---
# Integrador: dado un string con datos de alumnos en formato
# "nombre:nota1,nota2,nota3|nombre:nota1,nota2,nota3"
# calculá el promedio de cada uno y mostrá una tabla formateada.
# Entrada: "Ana:8,9,7|Luis:6,7,8|Sofia:10,9,10"