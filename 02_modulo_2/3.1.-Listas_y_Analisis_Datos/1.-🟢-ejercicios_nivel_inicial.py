#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
============================================================
# ANÁLISIS DE DATOS - NIVEL INICIAL
  EJERCICIOS DE ANÁLISIS DE DATOS CON LISTAS
  Curso: De cero a experto · 40 ejercicios (41 al 80)
  Objetivo: usar listas para procesar datos reales, calcular
  estadísticas básicas, filtrar, contar y detectar patrones.
  #! Todo con Python puro (sin pandas ni numpy).
  # ============================================================
  
#^ BLOQUE 1 — Estadística descriptiva básica (41 a 50)
----------------------------------------------------
41. Dada `temps = [36.5, 37.0, 36.8, 37.2, 36.9, 37.1, 36.7,
    37.3, 36.6, 37.0]` (temperaturas corporales en °C):
    calculá el promedio con un for y un acumulador, y dividí
    por len(). Mostrá el resultado con 2 decimales.
"""
temps = [36.5, 37.0, 36.8, 37.2, 36.9, 37.1, 36.7, 37.3, 36.6, 37.0]

suma = 0
for t in temps:
    suma += t  #! Solo acumulamos la suma dentro del bucle

#* Fuera del bucle, calculamos el promedio una sola vez
cantidad = len(temps)
promedio = suma / cantidad

print(f"El promedio de las temperaturas es de: {promedio:.2f} °C")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
42. Con la misma lista `temps`, calculá la temperatura mínima
    y la máxima usando un for (sin usar min() ni max()).
    Mostrá ambos valores.
"""
temps = [36.5, 37.0, 36.8, 37.2, 36.9, 37.1, 36.7, 37.3, 36.6, 37.0]

#! Paso 1: inicializar mínimo y máximo con el PRIMER elemento
minimo = temps[0]
maximo = temps[0]

#! Paso 2: recorrer la lista comparando
for t in temps:
    if t < minimo:
        minimo = t
    if t > maximo:
        maximo = t

print(f"Temperatura mínima: {minimo}")
print(f"Temperatura máxima: {maximo}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
 
"""
43. Calculá el **rango** de la lista `temps` (máximo - mínimo).
    Usá min() y max() esta vez. Mostrá el resultado.
"""
#? Este mismo ejercicio pero utilizando max y min

# Con lista
temps = [36.5, 37.0, 36.8, 37.2, 36.9, 37.1, 36.7, 37.3, 36.6, 37.0]

print(f"El regisro temperatura Mínimo es: {min(temps)}") 
print(f"El regisro temperatura Maximo es: {max(temps)}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
44. Dada `pesos = [1.2, 1.5, 0.9, 2.1, 1.8, 1.3, 1.6, 1.4,
    1.7, 1.1]` (pesos en kg de recién nacidos):
    calculá el promedio y mostrá cuántos bebés pesan más que
    el promedio y cuántos pesan menos.
"""

pesos = [1.2, 1.5, 0.9, 2.1, 1.8, 1.3, 1.6, 1.4, 1.7, 1.1]
p_min_promedio = []
p_max_promedio = []

# 1. Calcular el promedio UNA SOLA VEZ
promedio = round(sum(pesos) / len(pesos), 2)

# 2. Recorrer y clasificar
for p in pesos:
    if p < promedio:
        p_min_promedio.append(p)  # ← Agregar solo el elemento actual
    elif p > promedio: 
        p_max_promedio.append(p)  # ← Agregar solo el elemento actual

print(f"Promedio: {promedio} kg")
print(f"Siendo el promedio = {promedio} kg, los pesos menores que el promedio son: {p_min_promedio}")
print(f"Siendo el promedio = {promedio} kg, los pesos mayores que el promedio son: {p_max_promedio}")

#! ahora quiero averiguar teniendo en cuenta el promedio de los menores al promedio, que diferencia de peso hay, veamos:

promedio_min_promedio = round(sum(p_min_promedio)/ len(p_min_promedio), 2)
diferencia_min = promedio - promedio_min_promedio
print(f"La diferencia de los pesos menores al promedio es de: {diferencia_min}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
45. Calculá la **mediana** de `pesos`: ordená la lista con
    sorted(), y si tiene cantidad par de elementos, la mediana
    es el promedio de los dos del medio. Mostrá el resultado.
"""
numeros = [12, 5, 8, 15, 20, 3, 7, 10, 18, 9]

# 1. Ordenar la lista
numeros_ordenados = sorted(numeros)
print(f"La lista de numeros ordenados es: {numeros_ordenados}")

# 2. Cantidad de elementos
n = len(numeros_ordenados)  # 10

#! 3. Índices de los dos valores centrales, para calcular a posteriori la mediana
indice_izq = n // 2 - 1     # 4
indice_der = n // 2         # 5

#* 4. Promedio de los dos centrales
mediana = (numeros_ordenados[indice_izq] + numeros_ordenados[indice_der]) / 2

print(f"Valores centrales: {numeros_ordenados[indice_izq]} y {numeros_ordenados[indice_der]}")
print(f"La mediana es: {mediana}")
#--------------------------------------------
print("-" * 30)
#--------------------------------------------
#! una manera de hacerlo mas simple es usar la libreria

import statistics

numeros = [12, 5, 8, 15, 20, 3, 7, 10, 18, 9]
mediana = statistics.median(numeros)
print(f"La mediana es: {mediana}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
46. Dada `notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]`:
    calculá el promedio, la nota más alta y la más baja.
    Mostrá los tres valores.
"""
notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]
nota_alta = max(notas)
nota_baja = min(notas)
promedio = (nota_alta + nota_baja)/2
print(f"La nota mas alta es: {nota_alta}, la minima es: {nota_baja}")
print(f"Siendo el promedio de la nota max y min de: {promedio:.2f}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
47. Calculá la **varianza** de `notas`: para cada nota, restale
    el promedio y elevá al cuadrado; sumá todos esos valores y
    dividí por la cantidad de notas. Mostrá el resultado.
    
#! TEORICO:
La varianza es una medida estadística que cuantifica cuánto se dispersan o alejan 
los valores de un conjunto de datos respecto a su promedio (media).

Se calcula PRIMERO el promedio, SEGUNDO al promedio se le resta cada una de las notas
TERCERO, cada valor de la resta se lo eleva al cuadrado y todos los valores se los suma
CUARTO a la suma se la divide por la cantidad de elementos (notas de la lista), esa es la
#! varianza

Interpretación directa:
Varianza baja: los datos están muy agrupados y cerca del promedio.
Varianza alta: los datos están muy dispersos y alejados del promedio.
Varianza cero: todos los datos del conjunto son exactamente iguales.
"""

notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]

#! Paso 1: promedio
promedio = sum(notas) / len(notas)

#! Paso 2: diferencias (dato - promedio)
diferencias = []
for n in notas:
    diferencias.append(n - promedio)

#! Paso 3: elevar al cuadrado
cuadrados = []
for d in diferencias:
    cuadrados.append(d ** 2)

# Paso 4: varianza
varianza = sum(cuadrados) / len(cuadrados)

print(f"Promedio: {promedio:.2f}")
print(f"Varianza: {varianza:.2f}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
48. Calculá el **desvío estándar** de `notas`: es la raíz
    cuadrada de la varianza. Usá `math.sqrt()` (necesitás hacer
    `import math` arriba). Mostrá el resultado con 2 decimales.
"""
import math

notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]
varianza = 1.92
s_D = round(math.sqrt(varianza), 2) #* redondeo a dos decimales 
print(f"La desviacion estandart 🛠️  es: {s_D}")
#________________________________________________________

import math

notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]
varianza = 1.92
s_D = math.sqrt(varianza)
print(f"La desviacion estandart 🛠️  es: {s_D:.2f}") #* con dos decimales

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
49. Dada `edades = [25, 30, 28, 35, 42, 27, 31, 29, 33, 38]`:
    calculá el promedio y mostrá cuántas edades están dentro
    del rango [promedio - desvío, promedio + desvío].
    (Pista: usá math.sqrt para el desvío.)
"""
edades = [25, 30, 28, 35, 42, 27, 31, 29, 33, 38]
#! Paso 1: promedio
promedio = sum(edades) / len(edades)

#! Paso 2: diferencias (dato - promedio)
diferencias = []
for e in edades:
    diferencias.append(e - promedio)

#! Paso 3: elevar al cuadrado
cuadrados = []
for d in diferencias:
    cuadrados.append(d ** 2)

#! Paso 4: cálculo de la varianza
varianza = sum(cuadrados) / len(cuadrados)

#! Paso 5: cálculo del desvio estandar
S_d = math.sqrt(varianza)

#! Paso 6: cálculo de rango inf y sup
rango_inf = promedio - S_d
rango_sup = promedio + S_d

#! Paso 7: Transformar los numeros float en numeros enteros
import math
rango_inf = 26.80
rango_inf = math.ceil(rango_inf) #* salida 27
rango_sup = 36.80
rango_sup = math.ceil(rango_sup) #* salida 37

"""
DATOS:  [25, 30, 28, 35, 42, 27, 31, 29, 33, 38]

PROMEDIO = 32
DESVÍO   = 5

RANGO = [32 - 5 , 32 + 5] = [27 , 37]

LÍNEA NUMÉRICA:

  20   25   27   30   32   35   37   40   42
  |----|----|----|----|----|----|----|----|----|
            [===================]
            ↑ RANGO: de 27 a 37 ↑ hay numeros adentro de este rango:
            
"""
"""
DATOS:  [25, 30, 28, 35, 42, 27, 31, 29, 33, 38]
+--------+--------------------------------+-------------------------+
|  Edad  | ¿Está entre 26.80 y 36.80?     | Resultado               |
+--------+--------------------------------+-------------------------+
|   25   | NO (menor que 26.80)           | FUERA                   |
|   30   | SÍ                             | DENTRO                  |
|   28   | SÍ                             | DENTRO                  |
|   35   | SÍ                             | DENTRO                  |
|   42   | NO (mayor que 36.80)           | FUERA                   |
|   27   | SÍ                             | DENTRO                  |
|   31   | SÍ                             | DENTRO                  |
|   29   | SÍ                             | DENTRO                  |
|   33   | SÍ                             | DENTRO                  |
|   38   | NO (mayor que 36.80)           | FUERA                   |
+--------+--------------------------------+-------------------------+
| TOTAL: 7 adentro, 3 afuera.                                         |
+---------------------------------------------------------------------+
"""  
#! Paso 8: Contar cuántas edades están DENTRO del rango [27 y 37]
contador = 0
edades_en_rango = []

for e in edades:
    if e >= rango_inf and e <= rango_sup:
        contador += 1
        edades_en_rango.append(e)
#*___________________________________________________________________________

print(f"El rango inferior es: {rango_inf}")
print(f"El rango superior es {rango_sup}")

print(f"Las edades_en_rango son: {edades_en_rango}")
print(f"La cantidad de numeros en ese rango es de: {contador} de {len(edades)}") #! salida 7 de 10 

"""
A nivel estadístico, este resultado (7 adentro, 3 afuera) 
te está dando información crucial sobre cómo se comportan los datos de tu grupo.

 La "Regla del 68%" (Tu resultado la confirma)
 
En estadística, existe la Regla Empírica para distribuciones normales (en forma de campana):
Aproximadamente el 68% de los datos siempre cae dentro del rango de ±1 desvío estándar.
Aproximadamente el 95% cae dentro de ±2 desvíos estándar.
Tu resultado:
Tenes 7 de 10 edades adentro. Eso es el 70%.
Conclusión estadística: El 70% está extremadamente cerca del 68% teórico. 
Esto le dice al estadístico (o al analista de datos) que tu grupo de edades 
tiene una distribución muy "normal" y equilibrada. 
No hay un caos de datos ni una distorsión extrema.

💡 En una sola frase:
Que tengas 7 adentro y 3 afuera significa que tu grupo es mayoritariamente homogéneo 
(se comporta de manera predecible alrededor del promedio), 
pero tiene 3 casos excepcionales que se alejan de la norma 
y que, en un análisis real, serían los primeros en revisar.

"""
                
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
50. Normalizá la lista `edades` al rango [0, 1]: para cada
    valor x, calculá (x - min) / (max - min). Guardá los
    resultados en una nueva lista `edades_norm` y mostrala.
"""
"""
📊 Ejercicio 50 — Normalización explicada paso a paso
¿Qué significa "normalizar"?
Normalizar = transformar un conjunto de números para que todos queden entre 0 y 1, 
sin perder la proporción entre ellos.
Ejemplo visual simple
Imaginá estas edades: (20, 40, 60, 80)
La mínima es 20
La máxima es 80
El rango es 80 - 20 = 60
Quiero convertir esas edades a valores entre 0 y 1:
#!FORMULA
valor_normalizado = (x - mínimo) / (máximo - mínimo)

Edad original  →  Cálculo                    →  Normalizada
20             →  (20 - 20) / 60 = 0/60      →  0.00   (la más baja → 0)
40             →  (40 - 20) / 60 = 20/60     →  0.33
60             →  (60 - 20) / 60 = 40/60     →  0.67
80             →  (80 - 20) / 60 = 60/60     →  1.00   (la más alta → 1)

¿Para qué sirve normalizar en la vida real?
💡 Se usa muchísimo en análisis de datos y machine learning. Por ejemplo:
Si tenés pesos en kg (50 a 120) y alturas en cm (150 a 190), no podés 
compararlos directamente porque están en escalas distintas. 
Normalizás ambos a [0, 1] y ahí sí podés compararlos.
En redes neuronales, todas las entradas se normalizan para que el modelo aprenda mejor.
Se estudiara mas adelante
"""
#! lista original
edades = [25, 30, 28, 35, 42, 27, 31, 29, 33, 38]
#! calculo del minimo y el maximo de la lista
e_min = min(edades)
e_max = max(edades)
#! calculo del rango
rango = e_max - e_min 
#! normalizar cada edad con un bucle for
edades_norm = []
for x in edades:
    valor_normalizado = round((x - e_min) / rango ,2)
    edades_norm.append(valor_normalizado)
print(f"La lista original es: {edades}")
print(f"La lista con lo valores normalizados es: {edades_norm}")

"""
#* Porque no conviene ordenar la lista? por el tema de los indices, llevan asi valores estrictos:
indices:         0    1    2    3    4    5    6    7    8    9
Edad original:  [25,  30,  28,  35,  42,  27,  31,  29,  33,  38]
Edad normalizada:[0.0, 0.29,0.17,0.58,1.0, 0.12,0.35,0.23,0.47,0.76]
                  ↑                              ↑
                  índice 0 → edad 25 → norm 0.0   índice 4 → edad 42 → norm 1.0
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
#^ BLOQUE 2 — Filtrado y selección de datos (51 a 60)
--------------------------------------------------
51. Dada `ventas = [150, 200, 80, 300, 120, 250, 90, 180,
    220, 60]` (ventas diarias en pesos):
    creá una lista `altas` con las ventas #! mayores a 150.
    Mostrala.
"""
ventas = [150, 200, 80, 300, 120, 250, 90, 180, 220, 60]
altas = []
for v in ventas:
    if v > 150:
        altas.append(v)
print(f"Las ventas mayores a $ 150 son: {altas}")

#!__________________________________________________

#* 🚀 list comprehensions: es una manera de resolver el código de un modo comprimido y simple

ventas = [150, 200, 80, 300, 120, 250, 90, 180, 220, 60]
altas = [v for v in ventas if v > 150]
print(f"Las ventas mayores a $ 150 son: {altas}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
52. Con la misma `ventas`, creá una lista `bajas` con las
    ventas #!menores o iguales a 100.
    Mostrala.
"""
ventas = [150, 200, 80, 300, 120, 250, 90, 180, 220, 60]
bajas = [v for v in ventas if v <= 100]
print(f"Las ventas menores o iguales a $ 100 son: {bajas}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
53. Dada `temps = [36.5, 37.0, 38.2, 36.8, 39.1, 37.2, 36.9,
    38.5, 37.1, 36.6]`:
    creá una lista `fiebre` con las temperaturas mayores o
    iguales a 38.0. Mostrá cuántos casos de fiebre hay.
"""
temps = [36.5, 37.0, 38.2, 36.8, 39.1, 37.2, 36.9, 38.5, 37.1, 36.6]

fiebre = [t for t in temps if t >= 38]
contador= len(fiebre)
print(f"La cantidad de pac con fiebre es: {contador} y lista con fiebre es igual a: {fiebre}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
54. Dada `edades = [12, 45, 8, 34, 67, 3, 22, 17, 55, 14]`:
    separá en dos listas: `menores` (edad < 18) y `adultos`
    (edad >= 18). Mostrá ambas.
"""
edades = [12, 45, 8, 34, 67, 3, 22, 17, 55, 14]
menores = [m for m in edades if m < 18]
adultos = [a for a in edades if a >= 18]
print(f"La lista de menores es: {menores} y la lista de adultos es: {adultos}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
55. Dada `productos = ['leche', 'pan', 'gaseosa', 'arroz',
    'gaseosa', 'pan', 'leche', 'gaseosa']`:
    creá una lista `unicos` que contenga cada producto una
    sola vez, en el orden en que aparecen por primera vez.
    (Pista: usá `if producto not in unicos`.)
"""
productos = ['leche', 'pan', 'gaseosa', 'arroz', 'gaseosa', 'pan', 'leche', 'gaseosa']
unicos = []
for producto in productos:
    if producto not in unicos: #! not in PREGUNTA "NO ESTA? el elemento de la lista vacía --> True y lo agrega" 
            #! ITERA CON EL FOR y vemos que el producto, SÍ ESTA --> al responder no esta? dice Falso y no lo agrega 
        unicos.append(producto)
print(f"La lista de productos unicos es: {unicos}")

"""
TRACEO:
-------------------------------------------------------------------------------
Iter  producto    unicos ANTES                       not in?   Acción
----  ----------  ---------------------------------  --------  ----------------
 1    leche       []                                 True      → agrega leche
 2    pan         [leche]                            True      → agrega pan
 3    gaseosa     [leche, pan]                       True      → agrega gaseosa
 4    arroz       [leche, pan, gaseosa]              True      → agrega arroz
 5    gaseosa     [leche, pan, gaseosa, arroz]       False     ✗ ya existe
 6    pan         [leche, pan, gaseosa, arroz]       False     ✗ ya existe
 7    leche       [leche, pan, gaseosa, arroz]       False     ✗ ya existe
 8    gaseosa     [leche, pan, gaseosa, arroz]       False     ✗ ya existe

Resultado: ['leche', 'pan', 'gaseosa', 'arroz']

🎯 Regla clave para recordar

┌──────────────────────────────────────────────────────────────┐
│  if producto not in unicos:                                  │
│     ↑                                                        │
│     ¿NO está ya en la lista?                                 │
│                                                              │
│     → True  : lo agrego (es la PRIMERA vez que aparece)      │
│     → False : lo ignoro (ya lo agregué antes)                │
└──────────────────────────────────────────────────────────────┘
✅ Se conserva el ORDEN de la PRIMERA aparición de cada elemento.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
56. Dada `nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`:
    creá una lista `pares` con los números pares y otra
    `impares` con los impares. Usá el operador módulo `%`.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
57. Dada `palabras = ['hola', 'mundo', 'python', 'es',
    'genial', 'listas', 'ok']`:
    creá una lista `largas` con las palabras de 5 o más
    letras. Mostrala.
"""
palabras = ['hola', 'mundo', 'python', 'es', 'genial', 'listas', 'ok']

largas = []                          # lista vacía donde vamos a acumular

for palabra in palabras:             # recorremos cada palabra
    if len(palabra) >= 5:            # si tiene 5 o más letras
        largas.append(palabra)       # la agregamos a la lista nuevas

print(f"La lista de palabras con 5 letras es: {largas}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

#! version comprimida

largas = [ palabra for palabra in palabras if len(palabra) >= 5]
print(f"La lista de palabras con 5 letras es: {largas}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
58. Dada `pesos = [1.2, 1.5, 0.9, 2.1, 1.8, 1.3, 1.6, 1.4,
    1.7, 1.1]`:
    creá una lista `bajo_peso` con los pesos menores a 1.5 kg
    (recién nacidos de bajo peso). Mostrá cuántos hay.
"""
pesos = [1.2, 1.5, 0.9, 2.1, 1.8, 1.3, 1.6, 1.4, 1.7, 1.1]

contador = 0
bajo_peso = []
for p in pesos:
    if p < 1.5:
        bajo_peso.append(p)
        contador += 1
print(f"La cantidad de recien nacidos de bajo peso es de: {contador} y tienen el peso de: {bajo_peso}")

#! version comprimida

pesos = [1.2, 1.5, 0.9, 2.1, 1.8, 1.3, 1.6, 1.4, 1.7, 1.1]
bajo_peso = [p for p in pesos if p < 1.5]
cantidad = len(bajo_peso)
print(f"La cantidad de recien nacidos de bajo peso es de: {cantidad} y tienen el peso de: {bajo_peso}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
59. Dada `nums = [10, -3, 5, -8, 0, 12, -1, 7, -4, 9]`:
    separá en dos listas: `positivos` y `negativos` (el 0 no
    va en ninguna). Mostrá ambas.
"""
nums = [10, -3, 5, -8, 0, 12, -1, 7, -4, 9]

positivos = [p for p in nums if p > 0]
negativos = [p for p in nums if p < 0]

print(f"los positivos son {positivos} y los negativos son: {negativos}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
60. Dada `temps = [36.5, 37.0, 38.2, 36.8, 39.1, 37.2, 36.9,
    38.5, 37.1, 36.6]`:
    creá una lista `normales` con las temperaturas entre 36.5
    y 37.5 (inclusive). Mostrala.

"""
temps = [36.5, 37.0, 38.2, 36.8, 39.1, 37.2, 36.9, 38.5, 37.1, 36.6]

#* Opción 1: con and
normales = [t for t in temps if t >= 36.5 and t <= 37.5]
print(f"La lista de temperaturas normales es: {normales}")

#* Opción 2: más pythonic (comparación encadenada)
normales = [t for t in temps if 36.5 <= t <= 37.5]

print(f"La lista de temperaturas normales es: {normales}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
#^ BLOQUE 3 — Conteos, frecuencias y agrupaciones (61 a 70)
---------------------------------------------------------
61. Dada `notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]`:
    contá cuántos alumnos aprobaron (nota >= 6) y cuántos
    desaprobaban (nota < 6). Mostrá ambos números.
"""
notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]
aprobados = 0
desaprobados = 0

for n in notas:
    if n >= 6:
        aprobados += 1
    else:
        desaprobados += 1

print(f"Los Aprobados son: {aprobados} y los Desaprobados son: {desaprobados}")

#! List comprehensions con len()

notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]
aprobados = len([n for n in notas if n >= 6])
desaprobados = len([n for n in notas if n < 6])
print(f"La cantidad de aprobados son: {aprobados} y los desaprobados son: {desaprobados}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
62. Con la misma `notas`, contá cuántos alumnos sacaron cada
    nota distinta (del 5 al 10). Usá un for y el método
    count(). Mostrá algo como "Nota 5: 1 alumno", etc.
"""
"""
62. Con la misma `notas`, contá cuántos alumnos sacaron cada
    nota distinta (del 5 al 10). Usá un for y el método
    count(). Mostrá algo como "Nota 5: 1 alumno", etc.
"""
notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]

# Recorremos las notas del 5 al 10
for nota in range(5, 11):
    cantidad = notas.count(nota)
    print(f"Nota {nota}: {cantidad} alumno{'s' if cantidad != 1 else ''}")
"""
Explicación:

range(5, 11) genera los números 5, 6, 7, 8, 9, 10
notas.count(nota) cuenta cuántas veces aparece esa nota en la lista
El f-string muestra el resultado formateado
's' if cantidad != 1 else '' agrega la "s" de plural solo cuando hay más de 1 alumno
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
for nota in range(5, 11):
    print(f"Nota {nota}: {notas.count(nota)}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
63. Dada `productos = ['leche', 'pan', 'gaseosa', 'arroz',
    'gaseosa', 'pan', 'leche', 'gaseosa']`:
    contá cuántas veces aparece cada producto y mostrá el
    producto más vendido (el que tiene mayor count).
"""
productos = ['leche', 'pan', 'gaseosa', 'arroz', 'gaseosa', 'pan', 'leche', 'gaseosa']
#! Contar cada uno
print(f"leche: {productos.count('leche')}")
print(f"pan: {productos.count('pan')}")
print(f"gaseosa: {productos.count('gaseosa')}")
print(f"arroz: {productos.count('arroz')}")

#! Se puede resolver con 2 líneas, una manera mas simple:
mas_vendido = max(productos, key=productos.count)
print(f"El más vendido es: {mas_vendido} {productos.count(mas_vendido)} veces ")
"""
Parte                                          Significado
max(productos)              "Buscá el elemento más grande de la lista"
key=productos.count         "Pero no mires el nombre, mirá cuántas veces aparece cada uno"

✅ Resumen en una línea
key es una función que transforma cada elemento antes de compararlo. 
El elemento que produzca el valor más grande max (o más pequeño en min()) gana.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
64. Dada `edades = [12, 45, 8, 34, 67, 3, 22, 17, 55, 14,
    28, 41, 9, 60, 19]`:
    agrupá las edades en 3 franjas: 'menor' (< 18), 'adulto'
    (18 a 59), 'mayor' (>= 60). Contá cuántas hay en cada
    franja y mostrá los tres conteos.
"""
edades = [12, 45, 8, 34, 67, 3, 22, 17, 55, 14, 28, 41, 9, 60, 19]
e_menores = len([e_m for e_m in edades if e_m < 18 ])
e_adultos = len([e_a for e_a in edades if e_a >= 18 and e_a <= 59 ]) #! Para rangos tipo "entre 18 y 59", 
e_mayores = len([e_m for e_m in edades if e_m >= 60])                #! siempre se usa and 

print(f"Franja de menores recuento: {e_menores}, de adultos: {e_adultos} y de mayores: {e_mayores}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
65. Dada `ventas = [150, 200, 80, 300, 120, 250, 90, 180,
    220, 60, 175, 210, 95, 310, 140]`:
    contá cuántos días tuvieron ventas "buenas" (>= 200),
    "regulares" (entre 100 y 199) y "malas" (< 100).
"""
ventas = [150, 200, 80, 300, 120, 250, 90, 180, 220, 60, 175, 210, 95, 310, 140]

buenas = len([b for b in ventas if b >= 200])
regulares = len([r for r in ventas if 100 <= r <= 199]) 
malas = len([m for m in ventas if m < 100])
print(f"La ventas buenas son: {buenas}, las regulares son: {regulares} y las malas: {malas}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
66. Dada `letras = ['a', 'b', 'a', 'c', 'b', 'a', 'd', 'c',
    'a', 'b']`:
    construí un "diccionario manual" usando dos listas paralelas:
    `letras_unicas` y `cantidades`. Para cada letra única,
    guardá su cantidad. Mostrá ambas listas.
"""

#! Paso 1: lista original con letras repetidas
letras = ['a', 'b', 'a', 'c', 'b', 'a', 'd', 'c', 'a', 'b']

#! Paso 2: crear la lista de letras únicas (sin repetir)
letras_unicas = []

for letra in letras:
    if letra not in letras_unicas:      #* si todavía no está, la agrego
        letras_unicas.append(letra)

print(f"La lista de Letras únicas es: {letras_unicas}")

#! Paso 3: crear la lista de cantidades de esas letras
cantidades = []

for letra in letras_unicas:
    cantidad = letras.count(letra)      #* cuento cuántas veces aparece
    cantidades.append(cantidad)

print(f"Las Cantidades de esas letras son: {cantidades}")

"""
🔍 Explicación línea por línea

letras = ['a', 'b', 'a', 'c', 'b', 'a', 'd', 'c', 'a', 'b']

Línea                          | Qué hace
-------------------------------|---------------------------------------------------------
#! letras_unicas = []          | Creo una lista vacía donde voy a poner cada letra una vez
for letra in letras:           | Recorro la lista original letra por letra
if letra not in letras_unicas: | Pregunto: ¿esta letra ya la agregué? Si NO está, la agrego
letras_unicas.append(letra)    | Agrego la letra a la lista de únicas
-----------------------------------------------------------------------------------------
#* cantidades = []             | Creo otra lista vacía para las cantidades
for letra in letras_unicas:    | Recorro cada letra única
letras.count(letra)            | Cuento cuántas veces aparece esa letra en la lista original
cantidades.append(cantidad)    | Guardo ese número en la lista de cantidades
-----------------------------------------------------------------------------------------
"""
#! Paso 4: mostrar el resultado final de todo el código utilizado:
print("-" *30)
for letra, cantidad in zip(letras_unicas, cantidades):
    print(f"La letra '{letra}' aparece {cantidad} veces")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
67. Dada `pesos = [1.2, 1.5, 0.9, 2.1, 1.8, 1.3, 1.6, 1.4,
    1.7, 1.1]`:
    contá cuántos recién nacidos están en cada rango:
    'muy_bajo' (< 1.0), 'bajo' (1.0 a 1.49), 'normal'
    (1.5 a 2.0), 'alto' (> 2.0).
"""
pesos = [1.2, 1.5, 0.9, 2.1, 1.8, 1.3, 1.6, 1.4, 1.7, 1.1]

muy_bajo = len([m for m in pesos if m < 1.0])
bajo = len([b for b in pesos if b >= 1.0 and b <= 1.49])
normal = len([n for n in pesos if n >= 1.5 and n <= 2.0])
alto = len([a for a in pesos if a > 2.0])

print(f"Los rangos son: muy_bajos= {muy_bajo}, bajo= {bajo}, normal= {normal} y alto= {alto}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
68. Dada `nums = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5]`:
    encontrá la **moda** (el valor que más se repite). Usá
    count() dentro de un for.
"""
# --- EJERCICIO 68 ---
nums = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5]

moda = None        #! todavía no sabemos cuál es la moda
max_veces = 0      #! la mayor cantidad de repeticiones vistas hasta ahora

for n in nums:
    veces = nums.count(n)       #* cuento cuántas veces aparece n
    if veces > max_veces:       #* si aparece más que el récord anterior
        max_veces = veces       #* actualizo el récord
        moda = n                #* y actualizo la moda

print(f"La moda es {moda} y aparece {max_veces} veces.")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
69. Dada `palabras = ['hola', 'mundo', 'hola', 'python',
    'mundo', 'hola', 'hola', 'python']`:
    mostrá las 3 palabras más frecuentes, con su cantidad.
    (Pista: ordená por count de mayor a menor.)
"""
palabras = ['hola', 'mundo', 'hola', 'python','mundo', 'hola', 'hola', 'python']

a = palabras.count("hola")
b = palabras.count("mundo")
c = palabras.count("python")
print(f"Las frecuencias de hola es: {a}, la de mundo es: {b} y la de python es: {c}")
print("-"*30)
"""
⚠️ #! Lo que hay que corregir:
#! ---------------------------------------------
#* Tu solución tiene dos problemas:
------------------------------------------------
#^ No es escalable: si la lista tuviera 50 palabras distintas, tendrías que escribir 50 líneas de código. 
------------------------------------------------
#* El ejercicio pide una solución general que funcione con cualquier lista.
------------------------------------------------
#^ No ordenaste por frecuencia: el enunciado pedía "ordenar por count de mayor a menor".
------------------------------------------------
"""
"""
🎯 Solución 1: Con Counter (la esperada en este módulo)
"""
from collections import Counter

palabras = ['hola', 'mundo', 'hola', 'python','mundo', 'hola', 'hola', 'python']
#* Counter cuenta todo automáticamente y devuelve un objeto especial
frecuencias = Counter(palabras)
#* .most_common(3) devuelve las 3 más frecuentes, ya ordenadas
mas_frecuentes = frecuencias.most_common(3)
print("Las 3 palabras más frecuentes:")

for palabra, cantidad in mas_frecuentes:
    print(f"  {palabra}: {cantidad} veces")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
70. Dada `notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]`:
    construí una "tabla de distribución" con 5 intervalos:
    [0-2], [3-4], [5-6], [7-8], [9-10]. Contá cuántas notas
    caen en cada intervalo y mostrá la tabla.
"""
notas = [8, 7, 9, 6, 10, 5, 8, 7, 9, 6, 8, 7]

#!  Conteo por intervalo
i1 = len([n for n in notas if 0 <= n <= 2])
i2 = len([n for n in notas if 3 <= n <= 4])
i3 = len([n for n in notas if 5 <= n <= 6])
i4 = len([n for n in notas if 7 <= n <= 8])
i5 = len([n for n in notas if 9 <= n <= 10])

#! Tabla con f-strings alineadas (PEDIRLE A LA IA QUE TE escriba ESTE CODIGO DE ESTRUCTURA)
print(f"{'Intervalo':<12} | {'Cantidad':>8}")
print("-" * 24)
print(f"{'[0 - 2]':<12} | {i1:>8}")
print(f"{'[3 - 4]':<12} | {i2:>8}")
print(f"{'[5 - 6]':<12} | {i3:>8}")
print(f"{'[7 - 8]':<12} | {i4:>8}")
print(f"{'[9 - 10]':<12} | {i5:>8}")
print("-" * 24)
print(f"{'TOTAL':<12} | {i1 + i2 + i3 + i4 + i5:>8}")

"""
============================================
SINTAXIS GENERAL DE ALINEACIÓN EN F-STRINGS *** explicacion ***
============================================

# LÍNEA 1: Encabezado
#! print(f"{'Intervalo':<12} | {'Cantidad':>8}")

DESARME:
'Intervalo'  -> string literal
:<12         -> SIN carácter de relleno (usa espacios) + IZQUIERDA + ancho 12
" | "        -> separador literal (3 caracteres)
'Cantidad'   -> string literal
:>8          -> SIN carácter de relleno (usa espacios) + DERECHA + ancho 8

RESULTADO VISUAL:
"Intervalo   | Cantidad"
12 chars      8 chars

"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
#^ BLOQUE 4 — Series temporales y tendencias (71 a 80)
---------------------------------------------------
71. Dada `ventas_semana = [150, 200, 180, 220, 250, 300, 280]`
    (ventas de lunes a domingo):
    calculá el promedio diario y mostrá qué días estuvieron
    por encima del promedio.
"""
dias = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")
ventas_semana = [150, 200, 180, 220, 250, 300, 280]

#* Calcular promedio
promedio = round(sum(ventas_semana) / len(ventas_semana), 2)
print(f"Promedio diario: {promedio}")

#* Recorrer día y venta al mismo tiempo
for dia, venta in zip(dias, ventas_semana):
    if venta > promedio:
        print(f"{dia}: {venta} (por encima del promedio)")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
72. Con la misma `ventas_semana`, calculá la **diferencia**
    entre cada día y el anterior (ventas[1] - ventas[0],
    ventas[2] - ventas[1], ...). Guardá las diferencias en
    una lista `delta` y mostrala.
"""

ventas_semana = [150, 200, 180, 220, 250, 300, 280]

#? TRACEO 
dif1 = ventas_semana[1] - ventas_semana[0] #! ITERACION CON ventas_semana[i + 1] - ventas_semana[i]
dif2 = ventas_semana[2] - ventas_semana[1]
dif3 = ventas_semana[3] - ventas_semana[2]
dif4 = ventas_semana[4] - ventas_semana[3]
dif5 = ventas_semana[5] - ventas_semana[4]
dif6 = ventas_semana[6] - ventas_semana[5]

  
#!📝 codigo

#*📌 Pensamiento clave: cada vez que escribas dif1, dif2, que son variables... parate y preguntate:
#* "¿puedo reemplazar esto con un bucle?". Esa es la esencia de programar.

ventas_semana = [150, 200, 180, 220, 250, 300, 280]

delta = []
for i in range(len(ventas_semana) - 1): #! Cantidad de elementos: 7 → len(ventas_semana) = 7
#! PERO LOS índices válidos: 0, 1, 2, 3, 4, 5, 6 (el último es 6, NO 7) POR ESO EL - 1
    diferencia = ventas_semana[i + 1] - ventas_semana[i] #* SON LOS VALORES ITERABLES
    delta.append(diferencia)
print(f"delta: {delta}")
      
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
73. Con `delta` del ejercicio anterior, contá cuántos días
    las ventas subieron (delta > 0) y cuántos bajaron (delta < 0).
"""
dias = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")
delta = [50, -20, 40, 30, 50, -20]
contador = 0
for dia, d in zip(dias, delta):
    if d > 0:
      print(f"El {dia} con: {d}")   
      contador += 1
       
print(f"En total {contador} dias las ventas subieron")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
74. Dada `temps_dia = [36.5, 36.7, 36.9, 37.1, 37.3, 37.0,
    36.8, 37.2, 37.5, 37.8, 38.0, 37.9]` (temperaturas cada
    2 horas):
    encontrá en qué índice (momento del día) se registró la
    temperatura máxima. Usá un for con enumerate.
"""
temps_dia = [36.5, 36.7, 36.9, 37.1, 37.3, 37.0, 36.8, 37.2, 37.5, 37.8, 38.0, 37.9]






#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
75. Con la misma `temps_dia`, detectá si hay **tendencia
    creciente**: contá cuántos cambios consecutivos son
    positivos (temperatura sube respecto a la medición
    anterior). Si son más de la mitad del total, imprimí
    "Tendencia creciente".
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
76. Dada `produccion = [100, 105, 110, 108, 115, 120, 118,
    125, 130, 128]` (producción mensual):
    calculá el **promedio móvil** de 3 meses: para cada
    posición i >= 2, el promedio de los 3 valores anteriores.
    Guardá los resultados en `prom_movil` y mostrala.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
77. Dada `ventas = [150, 200, 80, 300, 120, 250, 90, 180,
    220, 60]`:
    detectá **outliers** usando el método del rango
    intercuartílico:
    a) Ordená la lista.
    b) Calculá Q1 (mediana de la mitad inferior) y Q3 (mediana
       de la mitad superior).
    c) IQR = Q3 - Q1.
    d) Un valor es outlier si es < Q1 - 1.5*IQR o > Q3 + 1.5*IQR.
    Mostrá los outliers.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
78. Dada `temps = [36.5, 37.0, 38.2, 36.8, 39.1, 37.2, 36.9,
    38.5, 37.1, 36.6, 40.2, 37.0, 35.8]`:
    calculá el promedio y el desvío estándar. Detectá outliers
    como valores a más de 2 desvíos del promedio. Mostrá los
    valores detectados y sus índices.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
79. Dada `edad_peso = [(1, 1.2), (2, 1.5), (3, 1.8), (4, 2.1),
    (5, 2.3), (6, 2.6), (7, 2.8), (8, 3.0), (9, 3.2),
    (10, 3.5)]` (edad en meses, peso en kg):
    separá en dos listas `edades` y `pesos` usando un for con
    desempaquetado de tuplas. Mostrá ambas.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
80. Con las listas `edades` y `pesos` del ejercicio anterior:
    calculá el **peso promedio por trimestre**:
    - Trimestre 1: meses 1 a 3
    - Trimestre 2: meses 4 a 6
    - Trimestre 3: meses 7 a 9
    - Trimestre 4: mes 10
    Usá slicing y mostrá el promedio de cada trimestre.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""

============================================================
  FIN DE LOS 40 EJERCICIOS DE ANÁLISIS DE DATOS

============================================================
"""