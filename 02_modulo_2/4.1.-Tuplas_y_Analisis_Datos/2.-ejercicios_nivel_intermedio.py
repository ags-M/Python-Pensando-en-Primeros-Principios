# ============================================
# BLOQUE 2: INTERMEDIO — ANÁLISIS DE DATOS CON TUPLAS
# Estadísticas, procesamiento, namedtuples,
# combinación con strings y f-strings
# ============================================


# --- EJERCICIO 41 ---
# Creá una namedtuple `Punto` con campos x, y. Instanciá (3, 4) e imprimí x.


# --- EJERCICIO 42 ---
# Con la namedtuple Punto anterior, creá una tupla de 3 puntos y calculá la suma de todas las x.


# --- EJERCICIO 43 ---
# Demostrá que una tupla con una lista adentro SÍ permite modificar la lista interna.
# t = (1, 2, [3, 4])  -> cambiá el 3 por 99 e imprimí.


# --- EJERCICIO 44 ---
# Usá una tupla como clave de un diccionario.
# dic = {(0,0): "origen", (1,1): "diagonal"}  -> imprimí el valor de (1,1).


# --- EJERCICIO 45 ---
# Escribí una función `min_max(t)` que reciba una tupla de números y devuelva
# una tupla (min, max) sin usar min() ni max().


# --- EJERCICIO 46 ---
# Escribí una función que reciba una tupla y devuelva (suma, promedio, cantidad).


# --- EJERCICIO 47 ---
# Dada `t = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)` dividila en 2 tuplas:
# una con los primeros 5 y otra con los restantes.


# --- EJERCICIO 48 ---
# Rotá una tupla `t = (1,2,3,4,5)` dos posiciones a la derecha -> (4,5,1,2,3).


# --- EJERCICIO 49 ---
# Dada `t = (1, 2, 3, 4, 5)` y un índice `i=2`, eliminá ese elemento devolviendo nueva tupla.


# --- EJERCICIO 50 ---
# Insertá el valor 99 en la posición 2 de la tupla (1,2,3,4,5).


# --- EJERCICIO 51 ---
# Dada `t = (1, 2, 2, 3, 3, 3, 4)` usá Counter para obtener las 2 más comunes.


# --- EJERCICIO 52 ---
# Dada una tupla de tuplas `matriz = ((1,2,3),(4,5,6),(7,8,9))` transponela.


# --- EJERCICIO 53 ---
# Verificá si una tupla es capicúa (se lee igual de izquierda a derecha que al revés).


# --- EJERCICIO 54 ---
# Dada `t = ((1,2),(3,4),(5,6))` devolvé la tupla con la suma de cada sub-tupla.


# --- EJERCICIO 55 ---
# Escribí una función `desempilar(t)` que devuelva (primer_elemento, resto_como_tupla).


# --- EJERCICIO 56 ---
# Dada `t = (1, 2, 3, 4, 5, 6, 7, 8, 9)` agrupala de a 3 en una tupla de tuplas.


# --- EJERCICIO 57 ---
# Dada `t = (1, 2, 3, 4, 5, 6)` generá todas las parejas posibles sin repetir (combinaciones de 2).


# --- EJERCICIO 58 ---
# Dada `t = (1, 2, 3, 4, 5, 6)` generá todas las permutaciones de 3 elementos.


# --- EJERCICIO 59 ---
# Dada una tupla de temperaturas semanales `temps = (22, 24, 23, 25, 26, 24, 23)`
# calculá la desviación de cada día respecto al promedio (día - promedio).


# --- EJERCICIO 60 ---
# Dada una tupla de ventas `ventas = (1500, 2300, 1800, 2100, 1900, 2500)`
# identificá qué meses tuvieron ventas por encima del promedio.
# (Asumí que el índice 0 = enero, 1 = febrero, etc.)


# --- EJERCICIO 61 ---
# Dada una tupla de calificaciones `notas = (8, 7, 9, 6, 10, 8, 7)`
# calculá la mediana (valor central si ordenás la tupla).


# --- EJERCICIO 62 ---
# Dada una tupla de edades `edades = (25, 30, 35, 40, 45, 50, 55)`
# calculá el rango (máximo - mínimo).


# --- EJERCICIO 63 ---
# Dada una tupla de precios `precios = (100, 150, 200, 250, 300)`
# aplicá un descuento del 10% a cada uno y devolvé una nueva tupla con los precios finales.


# --- EJERCICIO 64 ---
# Dada una tupla de strings `palabras = ("python", "es", "genial", "y", "poderoso")`
# devolvé una tupla con las longitudes de cada palabra.


# --- EJERCICIO 65 ---
# Dada una tupla de strings `frases = ("hola mundo", "python es genial", "adios")`
# devolvé una tupla con cada frase en mayúsculas.


# --- EJERCICIO 66 ---
# Dada una tupla de emails `emails = ("USUARIO1@DOMINIO.COM", "user2@site.com", "TEST@MAIL.ORG")`
# devolvé una tupla con todos los emails en minúsculas.


# --- EJERCICIO 67 ---
# Dada una tupla de nombres `nombres = ("  ana  ", "luis", "  sofia  ", "carlos")`
# devolvé una tupla con los nombres sin espacios extra y capitalizados.


# --- EJERCICIO 68 ---
# Dada una tupla de números `numeros = (15, 23, 8, 42, 16, 4)`
# devolvé una tupla con solo los números mayores a 10.


# --- EJERCICIO 69 ---
# Dada una tupla de strings `textos = ("abc123", "def456", "ghi789")`
# extraé solo los dígitos de cada string y devolvé una tupla de strings con solo números.


# --- EJERCICIO 70 ---
# Dada una tupla de coordenadas `coords = ((1,2), (3,4), (5,6), (7,8))`
# calculá la distancia euclidiana entre el primer y el último punto.
# Fórmula: sqrt((x2-x1)^2 + (y2-y1)^2)


# --- EJERCICIO 71 ---
# Dada una tupla de tuplas `datos = (("Ana", 25), ("Luis", 30), ("Sofía", 28))`
# devolvé una tupla con solo los nombres.


# --- EJERCICIO 72 ---
# Dada la misma tupla `datos`, devolvé una tupla con solo las edades.


# --- EJERCICIO 73 ---
# Dada una tupla de tuplas `productos = (("Manzana", 100, 1.5), ("Banana", 200, 0.8), ("Pera", 150, 1.2))`
# donde cada tupla es (nombre, cantidad, precio_unitario)
# calculá el total de cada producto (cantidad * precio) y devolvé una tupla con los totales.


# --- EJERCICIO 74 ---
# Con la misma tupla `productos`, calculá el total general (suma de todos los totales).


# --- EJERCICIO 75 ---
# Dada una tupla de strings `palabras = ("python", "java", "c", "javascript", "go")`
# devolvé una tupla con las palabras ordenadas por longitud (de menor a mayor).


# --- EJERCICIO 76 ---
# Dada una tupla de números `numeros = (5, 2, 8, 1, 9, 3, 7, 4, 6)`
# devolvé una tupla con los 3 números más grandes.


# --- EJERCICIO 77 ---
# Dada una tupla de strings `frases = ("hola mundo", "python es genial", "adios mundo")`
# contá cuántas veces aparece la palabra "mundo".


# --- EJERCICIO 78 ---
# Dada una tupla de tuplas `alumnos = (("Ana", (8, 9, 7)), ("Luis", (6, 7, 8)), ("Sofía", (10, 9, 10)))`
# calculá el promedio de cada alumno y devolvé una tupla de tuplas (nombre, promedio).


# --- EJERCICIO 79 ---
# Con la misma tupla `alumnos`, identificá quién tiene el promedio más alto.


# --- EJERCICIO 80 ---
# Dada una tupla de temperaturas `temps = (22, 24, 23, 25, 26, 24, 23, 27, 25, 24)`
# calculá la varianza (promedio de las diferencias al cuadrado respecto al promedio).