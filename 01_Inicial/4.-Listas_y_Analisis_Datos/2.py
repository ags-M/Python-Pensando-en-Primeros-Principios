"""
# ============================================================
# ANÁLISIS DE DATOS - NIVEL INTERMEDIO (Ejercicios 41 al 80)
# UCIN - Diccionarios, funciones, zip, enumerate
# ============================================================

# EJERCICIO 41
# Creá un diccionario con 5 neonatos y sus pesos:
# neonatos = {"Lucas": 2500, "Sofía": 1800, "Mateo": 3200,
#             "Valentina": 1500, "Tomás": 2900}
# Imprimí el nombre y peso de cada uno usando .items().

# EJERCICIO 42
# Con el mismo diccionario, calculá el peso promedio
# de los 5 neonatos.

# EJERCICIO 43
# Identificá qué neonato tiene el peso más bajo
# (usá un bucle y una variable "min_peso").

# EJERCICIO 44
# Creá una función llamada "es_pretérmino(eg)" que reciba
# una edad gestacional y retorne True si es < 37 semanas.

# EJERCICIO 45
# Usá la función anterior con una lista de eg:
# eg_list = [38, 32, 28, 36, 40, 34]
# Imprimí cuáles son pretérminos.

# EJERCICIO 46
# Creá una función "clasificar_temperatura(temp)" que retorne:
# "hipotermia" si < 36.5, "normal" si 36.5-37.4,
# "fiebre" si >= 37.5.

# EJERCICIO 47
# Aplicá la función anterior a esta lista:
# temps = [36.2, 37.0, 38.1, 36.8, 37.5, 35.9]
# Imprimí cada temperatura con su clasificación.

# EJERCICIO 48
# Tenés dos listas:
# nombres = ["Lucas", "Sofía", "Mateo"]
# pesos = [2500, 1800, 3200]
# Usá zip() para crear un diccionario {nombre: peso}.

# EJERCICIO 49
# Con el diccionario anterior, imprimí solo los neonatos
# con peso < 2500 g (bajo peso) usando un bucle.

# EJERCICIO 50
# Usá enumerate() para imprimir la posición y el valor
# de cada SatO2 en: sat = [92, 88, 95, 90, 85]

# EJERCICIO 51
# Creá una función "calcular_imc_pediátrico(peso_g, talla_cm)"
# que retorne el valor (peso en kg / (talla en m)^2).
# Probala con peso=3000g, talla=50cm.

# EJERCICIO 52
# Lista de diagnósticos de 10 neonatos:
# diag = ["pretérmino", "sepsis", "pretérmino", "ictericia",
#         "sepsis", "pretérmino", "hipoglucemia", "ictericia",
#         "sepsis", "pretérmino"]
# Contá cuántos hay de cada diagnóstico usando un diccionario.

# EJERCICIO 53
# Creá una función "rango_fc(fc)" que retorne:
# "bradicardia" si < 100, "normal" si 100-160,
# "taquicardia" si > 160.

# EJERCICIO 54
# Aplicá la función a: fc = [140, 95, 170, 120, 165]
# Imprimí cada FC con su clasificación.

# EJERCICIO 55
# Tenés una lista de listas (matriz) con pesos de 3 neonatos
# en 3 días:
# pesos_dia = [
#     [1500, 1520, 1540],  # neonato 1
#     [1800, 1790, 1810],  # neonato 2
#     [2000, 2030, 2050]   # neonato 3
# ]
# Calculá el peso promedio de cada neonato en los 3 días.

# EJERCICIO 56
# Con la matriz anterior, calculá el promedio diario
# de los 3 neonatos (promedio del día 1, día 2, día 3).

# EJERCICIO 57
# Creá una función "estado_hidratacion(diuresis)" que retorne:
# "oliguria" si < 1, "normal" si 1-3, "poliuria" si > 3.

# EJERCICIO 58
# Aplicá la función a:
# diu = [0.8, 2.5, 3.5, 1.2, 0.5]
# Imprimí cada valor con su estado.

# EJERCICIO 59
# Lista de medicamentos y dosis:
# meds = [("cafeína", 20), ("ampicilina", 50),
#         ("gentamicina", 4), ("cafeína", 20)]
# Convertí la lista a un diccionario acumulando dosis
# si el medicamento se repite.

# EJERCICIO 60
# Creá una función "apgar_interpretacion(valor)" que retorne:
# "deprimido" si < 4, "moderado" si 4-6, "normal" si >= 7.

# EJERCICIO 61
# Aplicá la función a apgar1 = [8, 3, 9, 5, 7, 2]
# e imprimí cada valor con su interpretación.

# EJERCICIO 62
# Tenés un diccionario con signos vitales de un neonato:
# sv = {"fc": 140, "fr": 50, "sat": 95, "temp": 37.0, "pas": 60}
# Imprimí solo los valores que estén fuera de rango:
# fc: 100-160, fr: 30-60, sat: >=90, temp: 36.5-37.4, pas: 50-70

# EJERCICIO 63
# Lista de pesos semanales de un prematuro (8 semanas):
# pesos = [1200, 1250, 1310, 1380, 1450, 1520, 1600, 1680]
# Calculá el incremento semanal promedio.

# EJERCICIO 64
# Con la lista anterior, usá comprensión de listas para crear
# una lista con los incrementos semanales.

# EJERCICIO 65
# Creá una función "calcular_dosis_cafeina(peso_kg)" que retorne
# la dosis de carga (20 mg/kg) y la dosis de mantenimiento
# (10 mg/kg/día).

# EJERCICIO 66
# Aplicá la función a pesos = [1.2, 1.5, 1.8, 2.0, 2.5]
# e imprimí cada dosis.

# EJERCICIO 67
# Lista de egresos de UCIN por trimestre:
# egresos = [15, 18, 20, 22]
# Calculá el porcentaje que representa cada trimestre
# respecto al total anual.

# EJERCICIO 68
# Tenés dos listas:
# dias_internacion = [5, 12, 3, 20, 8]
# costos_dia = [50000, 50000, 50000, 80000, 50000]
# Usá zip() para calcular el costo total por neonato.

# EJERCICIO 69
# Con el resultado anterior, calculá el costo promedio
# por internación.

# EJERCICIO 70
# Creá una función "evaluar_prematuridad(eg)" que retorne:
# "extremo" si < 28, "muy pretérmino" si 28-31,
# "pretérmino" si 32-36, "término" si >= 37.

# EJERCICIO 71
# Aplicá la función a eg_list = [26, 30, 34, 38, 32, 40]
# e imprimí cada clasificación.

# EJERCICIO 72
# Diccionario con neonatos y sus Apgar al minuto y a los 5 min:
# apgar = {"Lucas": (8, 9), "Sofía": (6, 8), "Mateo": (3, 7),
#          "Valentina": (7, 9), "Tomás": (5, 8)}
# Imprimí solo los que tuvieron Apgar1 < 7.

# EJERCICIO 73
# Con el diccionario anterior, calculá el promedio de mejora
# (Apgar5 - Apgar1) de todos los neonatos.

# EJERCICIO 74
# Lista de hemocultivos (positivo/negativo) de 10 neonatos:
# hc = ["neg", "pos", "neg", "neg", "pos", "neg",
#       "pos", "neg", "neg", "neg"]
# Calculá el porcentaje de hemocultivos positivos.

# EJERCICIO 75
# Creá una función "calcular_igf(peso_g, talla_cm)" que retorne
# el Índice de Ganancia de Peso fetal (ficticio):
# (peso / talla) * 100

# EJERCICIO 76
# Aplicá la función a:
# datos = [(2500, 48), (1800, 42), (3200, 50)]
# e imprimí cada resultado.

# EJERCICIO 77
# Lista de pesos al nacer y al alta:
# nacer = [1500, 1800, 2000, 1200, 2500]
# alta = [3000, 3200, 3500, 2800, 3800]
# Usá comprensión de listas para calcular el % de incremento
# de peso de cada neonato.

# EJERCICIO 78
# Diccionario con causas de ingreso a UCIN y frecuencias:
# causas = {"pretérmino": 45, "sepsis": 20, "asfixia": 15,
#           "malformación": 10, "otra": 10}
# Calculá el porcentaje que representa cada causa.

# EJERCICIO 79
# Con el diccionario anterior, imprimí las causas que
# representan más del 15% del total.

# EJERCICIO 80
# Lista de horas de sueño de 10 neonatos:
# horas = [18, 20, 16, 22, 19, 21, 17, 23, 15, 20]
# Calculá la media, la moda (valor más repetido) y
# el rango (max - min).

"""
