# ============================================
# BLOQUE 7 de 8 — LISTAS ANIDADAS Y COMBINADAS
# ============================================
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 31 ---
# Dada `matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` imprimí el valor 5.

matriz = [[1, 2, 3], 
          [4, 5, 6], 
          [7, 8, 9]]
print(f"Lo solicitado es el valor: {matriz[1][1]}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 32 ---
# Con la misma matriz, imprimí el valor 9.

matriz = [[1, 2, 3], 
          [4, 5, 6], 
          [7, 8, 9]]

print(f"Lo solicitado es el valor: {matriz[2][2]}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 33 ---
# Dada `matriz = [[1, 2], [3, 4], [5, 6]]` imprimí cada sublista en una línea.

matriz = [[1, 2], 
          [3, 4], 
          [5, 6]]

for sublista in matriz:
    print(sublista)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 34 ---
# Dada `matriz = [[1, 2], [3, 4], [5, 6]]` sumá todos los números
# usando un for anidado (for dentro de for).
"""
🔑 La lógica del for anidado
Necesitamos dos bucles, uno dentro del otro:
For externo: recorre cada fila de la matriz
For interno: recorre cada número dentro de esa fila

traceo:
El for externo dice: "toma la primera fila"
El for interno dice: "ahora recorré cada número de esa fila y sumalo"
Cuando termina el for interno, el externo pasa a la siguiente fila
Y así hasta terminar todas las filas
"""

matriz = [[1, 2], 
          [3, 4], 
          [5, 6]]

#* Paso 1: creo el acumulador (empieza en 0)
total = 0

#* Paso 2: for externo → recorre cada fila
for fila in matriz:
    # Paso 3: for interno → recorre cada número de esa fila
    for numero in fila:
        # Paso 4: sumo el número al total
        total = total + numero

#* Paso 5: imprimo el resultado final
print(f"La suma total es: {total}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 35 ---
# Dadas dos listas `a = [1, 2, 3]` y `b = [4, 5, 6]` creá una nueva lista
# que sea la concatenación de ambas (usá el operador +).

a = [1, 2, 3]
b = [4, 5, 6]
suma = a + b
print(f"La concatenación de ambas es: {suma}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#* 📘 Refuerzo General — Ejercicios Integradores

# ============================================
#! BLOQUE 7 de 8 — MEZCLA DE CONCEPTOS
# ============================================


# --- EJERCICIO 31 ---
# Dada `palabras = ["python", "java", "c", "javascript", "go"]`
# devolvé una nueva lista con las longitudes de cada palabra.
# (Usá un for + append con len().)

palabras = ["python", "java", "c", "javascript", "go"]
l_long = []
for palabra in palabras:
    l_long.append(len(palabra))
print(f"La lista con las longuitudes de cada palabra es: {l_long}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 32 ---
# Dada `tupla = ("hola", "mundo", "python")`
# uní los elementos en un solo string separado por espacios
# usando " ".join().

tupla = ("hola", "mundo", "python")
resultado = " - ".join(tupla)
print(resultado)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 33 ---
# Dada `matriz = [[1, 2], [3, 4], [5, 6]]`
# sumá todos los números usando un for anidado.
# (Fuera de los for, imprimí el total.)

matriz = [[1, 2], 
          [3, 4], 
          [5, 6]]
suma = 0
for fila in matriz:
    for n in fila:
        suma += n
print(f"La suma de todos los numeros de la matriz es: {suma} ")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 34 ---
# Dada `frase = "anita lava la tina"`
# verificá si es palíndromo (se lee igual al revés, ignorando espacios).
# (Pista: quitá los espacios con replace, convertí a minúsculas,
#  y compará con [::-1].)
"""
📌 Parte 1: ¿Cómo replace(" ", "") quita los espacios?
La clave está en entender qué significa cada argumento del replace(): lo viejo se cambia por lo nuevo

frase.replace(" ", "")
#       ↑      ↑    ↑
#       |      |    └── POR ESTO (string vacío = "nada") #* esto es lo nuevo por lo que se cambia lo viejo
#       |      └────── ESTO (un espacio " ") #! esto es lo viejo
#       └───────────── SOBRE ESTE string

"""

frase = "anita lava la tina"
limpia = frase.replace(" ", "").lower()
invertida = limpia[::-1]

if limpia == invertida:
    print("Es palíndromo, se lee al derecho lo mismo que al revés")
else:
    print("No es palíndromo")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 35 ---
# Dada `lista = [1, 2, 3]` y `tupla = (4, 5, 6)`
# convertí la tupla a lista, concatená ambas, y devolvé una tupla final
# con el resultado. Imprimila.

lista = [1, 2, 3]
tupla = (4, 5, 6)

#! Paso 1: convierto la tupla a lista
tupla_como_lista = list(tupla)

#! Paso 2: concateno las dos listas con el operador +
concatenada = lista + tupla_como_lista

#! Paso 3: convierto el resultado a tupla
tupla_final = tuple(concatenada)

#! Paso 4: imprimo la tupla final y su tipo
print(f"Tupla final: {tupla_final}")
print(f"Tipo: {type(tupla_final)}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------