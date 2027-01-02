# ============================================
# BLOQUE 8 de 8 — INTEGRADORES
# ============================================

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 36 ---
# Dada `notas = [8, 7, 9, 6, 10, 8, 7]` calculá el promedio usando
# un acumulador y len().

notas = [8, 7, 9, 6, 10, 8, 7]
acumulador = 0
for n in notas:
    acumulador += n
    promedio = acumulador / len(notas)
print(f"El promedio es: {promedio:.2f}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 37 ---
# Dada `ventas = [1500, 2300, 1800, 2100, 1900, 2500]` calculá:
# - Total de ventas
# - Promedio
# - Mes con mayor venta (usá max() y ¿cual es el mes? usa el index())

ventas = [1500, 2300, 1800, 2100, 1900, 2500]
total_ventas = 0
for v in ventas:
    total_ventas += v
    promedio = total_ventas / len(ventas)
print(f"El total de ventas fue: {total_ventas}, con un promedio de: {promedio:.2f}")
venta_mayor = max(ventas)
print(f"La venta mayor fue: {venta_mayor}")
ventas = [1500, 2300, 1800, 2100, 1900, 2500]
mes_mayor = ventas.index(venta_mayor)   #! → 5 (el índice) recordar indices 0 1 2 3 4 5 6 ....
print(f"La venta mayor fue en el mes {mes_mayor + 1}") #! → La venta mayor fue en el mes 6

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 38 ---
# Dada `palabras = ["python", "java", "c", "javascript", "go"]`
# encontrá la palabra más larga usando max() con key=len.

palabras = ["python", "java", "c", "javascript", "go"]

mas_larga = max(palabras, key=len) #! Busco la palabra más larga
print(f"La palabra más larga es: {mas_larga}") #* # Imprimo la palabra y su longitud
print(f"Y tiene {len(mas_larga)} caracteres")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 39 ---
# Dada `numeros = [5, 2, 8, 1, 9, 3, 7, 4, 6]` devolvé una nueva lista
# con los 3 números más grandes.
# (Pista: ordená la lista y usá slicing)

numeros = [5, 2, 8, 1, 9, 3, 7, 4, 6]
ordenada = sorted(numeros)
rebanada = ordenada[:-3]
print(f"Lo solicitado es: {rebanada}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 40 ---
# Dada `nombres = ["  Ana  ", "luis", "  SOFIA  ", "Carlos"]`
# creá una nueva lista con los nombres limpios (sin espacios) y capitalizados.
# (Pista: usá strip() y capitalize() dentro de un for)

nombres = ["  Ana  ", "luis", "  SOFIA  ", "Carlos"]
nombres_c = []
for n in nombres:
    nombres_c.append(n.strip().capitalize())
print(f"La lista modificada es: {nombres_c}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#* 📘 Refuerzo General — Ejercicios Integradores

# ============================================
#! BLOQUE 8 de 8 — INTEGRADORES FINALES
# ============================================


# --- EJERCICIO 36 ---
# Dada `notas = (8, 7, 9, 6, 10, 8, 7)` (tupla)
# calculá el promedio usando un for con acumulador y len().
# (Recordá: el promedio se calcula FUERA del for.)

notas = (8, 7, 9, 6, 10, 8, 7)
suma = 0
for n in notas:
    suma += n
promedio = suma / len(notas)
print(f"El promedio de las notas es: {promedio:.2f}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# --- EJERCICIO 37 ---
# Dada `ventas = [1500, 2300, 1800, 2100, 1900, 2500]`
# calculá: total, promedio, y el mes con mayor venta.
# Para el mes, usá max() e index(), y recordá sumar 1 al índice.

ventas = [1500, 2300, 1800, 2100, 1900, 2500]
total = 0
for v in ventas:
    total += v
promedio = total / len(ventas)
print(f"El total de las ventas es: {total} y el promedio de ventas es: {promedio:.2f}")
mes_mayor = max(ventas)
print(f"El mes con mayor ingreso es de: {mes_mayor}")
indice = ventas.index(mes_mayor) + 1
print(f"El mes de referencia con mayor ingreso fue el: {indice} ")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 38 ---
# Dada `palabras = ("python", "java", "c", "javascript", "go")` (tupla)
# encontrá la palabra más larga usando max() con key=len.
# Imprimí la palabra y su longitud.
"""
🎯 Ejercicio 38 — Palabra más larga con max() y key=len:
💡 Concepto clave antes de que lo intentes
La función max() normalmente devuelve el valor más grande con enteros:
max([3, 1, 4, 1, 5])  → #! salida 5

PERO cuando se trabaja con strings, max() los compara alfabéticamente, #! NO por longitud:
python
max(["python", "java", "c"])  →  "python"  (#* por orden alfabético, NO por largo)

ENTONCES Para decirle a max() qué criterio usar, se usa el parámetro key=:

"""
palabras = ("python", "java", "c", "javascript", "go")

#! Paso 1: encontrá la palabra más larga usando max() con key=len
palabra_mas_larga = max(palabras, key=len)

#! Paso 2: imprimí la palabra
print(f"La palabra mas larga es: {palabra_mas_larga}")

#! Paso 3: imprimí también su longitud usando len()
mas_larga = len(palabra_mas_larga)
print(f"La palabra mas larga tiene: {mas_larga} caracteres")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 39 ---
# Dada `numeros = [5, 2, 8, 1, 9, 3, 7, 4, 6]`
# devolvé una nueva lista con los 3 números más grandes.
# (Pista: usá sorted() y slicing con índices negativos [-3:].)

numeros = [5, 2, 8, 1, 9, 3, 7, 4, 6]
lista_ordenada = sorted(numeros)
nueva = lista_ordenada[-3:]
print(f"Los tres numeros mas grandes son: {nueva}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# --- EJERCICIO 40 ---
# Dada una tupla de tuplas:
# `alumnos = (("Ana", (8, 9, 7)), ("Luis", (6, 7, 8)), ("Sofía", (10, 9, 10)))`
# calculá el promedio de cada alumno e imprimí:
# "Ana: 8.00", "Luis: 7.00", "Sofía: 9.67"
# (Usá un for, un acumulador interno, y f-string con formato .2f)

alumnos = (("Ana", (8, 9, 7)), ("Luis", (6, 7, 8)), ("Sofía", (10, 9, 10)))

for nombre, notas in alumnos:
    suma = 0
    for nota in notas:
        suma = suma + nota
    promedio = suma / len(notas)
    print(f"{nombre}: {promedio:.2f}")


#--------------------------------------------
print("-" * 50)
#--------------------------------------------

