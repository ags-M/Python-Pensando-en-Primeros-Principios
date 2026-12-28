# ============================================
# BLOQUE 1: INICIAL
# Librerías: math, statistics, random
# ============================================

import math
import statistics
import random


# --- EJERCICIO 1 ---
# Dada la tupla `numeros = (16, 25, 36, 49, 64)`
# usá math.sqrt() para calcular la raíz cuadrada de cada uno.
# Devolvé una nueva tupla con los resultados.


# --- EJERCICIO 2 ---
# Dada `t = (3.7, 2.1, 5.9, 1.2, 4.8)`
# usá math.ceil() y math.floor() sobre cada elemento.
# Devolvé dos tuplas: una con los ceil y otra con los floor.


# --- EJERCICIO 3 ---
# Calculá el área de un círculo de radio 5 usando math.pi.
# Fórmula: area = math.pi * radio ** 2
# Redondeá el resultado a 2 decimales con round().


# --- EJERCICIO 4 ---
# Dada una tupla de notas `notas = (8, 7, 9, 6, 10, 8, 7, 9)`
# usá statistics.mean() para calcular el promedio.


# --- EJERCICIO 5 ---
# Con la misma tupla `notas`, usá statistics.median() para obtener la mediana.


# --- EJERCICIO 6 ---
# Con la misma tupla `notas`, usá statistics.mode() para obtener la moda.
# (Si hay empate, statistics.mode() devuelve la primera que encuentra.)


# --- EJERCICIO 7 ---
# Con la misma tupla `notas`, usá statistics.stdev() para calcular
# la desviación estándar muestral.


# --- EJERCICIO 8 ---
# Con la misma tupla `notas`, usá statistics.variance() para calcular la varianza.


# --- EJERCICIO 9 ---
# Usá random.randint(1, 10) para generar una tupla de 20 números aleatorios.
# (Usá un bucle for con range(20) y tuple().)


# --- EJERCICIO 10 ---
# Generá una tupla de 15 floats aleatorios entre 0 y 100 usando random.uniform().


# --- EJERCICIO 11 ---
# Dada la tupla `meses = ("ene", "feb", "mar", "abr", "may", "jun",
#                         "jul", "ago", "sep", "oct", "nov", "dic")`
# usá random.choice() para elegir un mes al azar e imprimilo.


# --- EJERCICIO 12 ---
# Con la misma tupla `meses`, usá random.sample() para elegir 3 meses al azar
# sin repetición.


# --- EJERCICIO 13 ---
# Fijá la semilla con random.seed(42), luego generá una tupla de 10 enteros
# aleatorios entre 1 y 100. Corré el código dos veces y verificá que
# los resultados son idénticos.

# ============================================
# BLOQUE 2: INTERMEDIO
# Librerías: collections, itertools
# ============================================

from collections import Counter, namedtuple, defaultdict
import itertools
import statistics


# --- EJERCICIO 14 ---
# Dada `letras = ("a", "b", "a", "c", "b", "a", "d", "a")`
# usá Counter para contar las frecuencias.
# Imprimí el Counter completo.


# --- EJERCICIO 15 ---
# Con el Counter anterior, usá .most_common(2) para obtener
# las 2 letras más frecuentes.


# --- EJERCICIO 16 ---
# Dada una tupla de ventas `ventas = (1500, 2300, 1500, 1800, 2300, 2300, 1500)`
# usá Counter para saber cuántas veces apareció cada monto.


# --- EJERCICIO 17 ---
# Creá una namedtuple `Producto` con campos: nombre, precio, stock.
# Instanciá 3 productos y guardalos en una tupla.
# Imprimí el nombre del segundo producto.


# --- EJERCICIO 18 ---
# Con la tupla de namedtuple Producto anterior, calculá el precio promedio
# usando statistics.mean() sobre los precios.


# --- EJERCICIO 19 ---
# Con la misma tupla de productos, calculá el valor total del inventario
# (suma de precio * stock para cada producto).


# --- EJERCICIO 20 ---
# Creá una namedtuple `Alumno` con campos: nombre, notas (tupla).
# Creá 4 alumnos con 3 notas cada uno.
# Calculá el promedio de cada alumno usando statistics.mean().


# --- EJERCICIO 21 ---
# Con los mismos alumnos, identificá quién tiene el promedio más alto.


# --- EJERCICIO 22 ---
# Dada `t = (1, 2, 3, 4)` usá itertools.combinations(t, 2)
# para generar todas las parejas posibles sin repetir.
# Convertí el resultado en tupla e imprimilo.


# --- EJERCICIO 23 ---
# Con la misma tupla, usá itertools.permutations(t, 2)
# para generar todas las parejas ordenadas.


# --- EJERCICIO 24 ---
# Dadas `t1 = ("a", "b")` y `t2 = (1, 2, 3)`
# usá itertools.product() para generar el producto cartesiano.
# Imprimí todas las combinaciones.


# --- EJERCICIO 25 ---
# Dadas `t1 = (1, 2, 3)` y `t2 = (4, 5, 6)`
# usá itertools.chain() para concatenarlas en una sola tupla.


# --- EJERCICIO 26 ---
# Dada `palabras = ("python", "java", "c", "go", "rust", "python", "java")`
# usá Counter para obtener las 3 palabras más frecuentes.


# --- EJERCICIO 27 ---
# Dada una tupla de temperaturas `temps = (22, 24, 23, 25, 26, 24, 23, 27, 25, 24)`
# calculá: promedio, mediana, moda, desviación estándar y varianza
# usando functions de statistics.
# Imprimí todos los valores con f-strings formateados a 2 decimales.

# ============================================
# BLOQUE 3: AVANZADO
# Librerías: itertools avanzado, datetime,
# integradores con múltiples librerías
# ============================================

import itertools
from collections import Counter, namedtuple, defaultdict
from datetime import date, datetime, timedelta
import statistics
import math
import random


# --- EJERCICIO 28 ---
# Dada `t = (1, 2, 3, 4, 5, 6)` usá itertools.combinations(t, 3)
# para generar todas las combinaciones de 3 elementos.
# Contá cuántas combinaciones hay en total.


# --- EJERCICIO 29 ---
# Dada `t = (1, 2, 3, 4)` usá itertools.permutations(t)
# para generar todas las permutaciones posibles (sin especificar k).
# Contá cuántas permutaciones hay.


# --- EJERCICIO 30 ---
# Dada una tupla de números `numeros = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)`
# usá itertools.groupby() para agruparlos en "pares" e "impares".
# Pista: key=lambda x: "par" if x % 2 == 0 else "impar"
# (Recordá ordenar primero por la misma clave para que groupby funcione.)


# --- EJERCICIO 31 ---
# Creá una namedtuple `Venta` con campos: fecha (date), monto, producto.
# Creá 5 ventas con fechas distintas de enero 2025.
# Calculá el monto total vendido.


# --- EJERCICIO 32 ---
# Con las mismas ventas, calculá cuántos días pasaron entre la primera
# y la última venta usando timedelta.


# --- EJERCICIO 33 ---
# Usá datetime.now() para obtener la fecha y hora actual.
# Calculá qué fecha será dentro de 100 días usando timedelta.


# --- EJERCICIO 34 ---
# Dada una tupla de fechas de nacimiento (como objetos date),
# calculá la edad de cada persona al día de hoy (2026-12-20).
# nacimientos = (date(1990, 5, 15), date(1985, 11, 3), date(2000, 2, 28))


# --- EJERCICIO 35 ---
# Generá una tupla de 50 temperaturas aleatorias entre 15 y 35 grados
# usando random.uniform(). Luego calculá:
# - Promedio
# - Mediana
# - Desviación estándar
# - Temperatura máxima y mínima
# - Rango térmico (máx - mín)


# --- EJERCICIO 36 ---
# Creá una namedtuple `Paciente` con campos: id, edad, peso, altura.
# Generá 10 pacientes con datos aleatorios:
# - edad: entre 20 y 80
# - peso: entre 50 y 110 kg
# - altura: entre 1.50 y 1.95 m
# Calculá el IMC de cada uno (peso / altura**2) y devolvé una tupla
# de tuplas (id, imc) redondeado a 2 decimales.


# --- EJERCICIO 37 ---
# Con los pacientes del ejercicio anterior, clasificá en:
# - Bajo peso: IMC < 18.5
# - Normal: 18.5 <= IMC < 25
# - Sobrepeso: 25 <= IMC < 30
# - Obesidad: IMC >= 30
# Usá Counter para contar cuántos pacientes hay en cada categoría.


# --- EJERCICIO 38 ---
# Dada una tupla de 100 calificaciones aleatorias entre 1 y 10
# (generala con random.randint()), agrupá en rangos usando defaultdict(int):
# - "1-3": Deficiente
# - "4-6": Regular
# - "7-8": Bueno
# - "9-10": Excelente
# Contá cuántos alumnos hay en cada rango.


# --- EJERCICIO 39 ---
# Simulá 1000 lanzamientos de un dado de 6 caras (random.randint(1, 6)).
# Guardá los resultados en una tupla.
# Usá Counter para verificar que la distribución es aproximadamente uniforme
# (cada cara debería aparecer cerca de 166 veces).
# Calculá el promedio de los lanzamientos con statistics.mean().


# --- EJERCICIO 40 ---
# INTEGRADOR FINAL:
# Creá una namedtuple `Empleado` con campos: id, nombre, departamento, salario, fecha_contratacion.
# Generá 20 empleados con datos aleatorios:
# - departamentos: ("Ventas", "IT", "Marketing", "RRHH", "Producción")
# - salarios: entre 30000 y 120000
# - fechas de contratación: entre 2015 y 2024 (generá años, meses y días al azar)
#
# Luego calculá:
# - Salario promedio general
# - Salario promedio por departamento (usá defaultdict(list))
# - Empleado con mayor salario
# - Empleado más antiguo (fecha de contratación más vieja)
# - Cantidad de empleados por departamento (usá Counter)
# - Antigüedad promedio en años (usando la fecha de hoy 2026-12-20)
#
# Mostrá todo en una tabla formateada con f-strings.
