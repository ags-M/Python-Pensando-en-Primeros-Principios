"""
# ============================================================
# ANÁLISIS DE DATOS - NIVEL AVANZADO (Ejercicios 81 al 120)
# UCIN - Análisis estadístico, datasets, visualización conceptual
# ============================================================
# NOTA: Para estos ejercicios podés usar pandas si lo tenés
# instalado (import pandas as pd). Si no, usá listas/diccionarios.

# EJERCICIO 81
# Creá un DataFrame (o lista de diccionarios) con 10 neonatos:
# columnas: nombre, eg, peso, apgar1, apgar5, dias_internacion
# Datos de ejemplo a tu elección.

# EJERCICIO 82
# Con el dataset anterior, filtrá los pretérminos (eg < 37)
# e imprimí sus nombres y pesos.

# EJERCICIO 83
# Calculá el peso promedio de los pretérminos vs los a término.

# EJERCICIO 84
# Agrupá los neonatos por rango de eg:
# < 28, 28-31, 32-36, >= 37
# Contá cuántos hay en cada grupo.

# EJERCICIO 85
# Calculá la correlación entre eg y peso al nacer
# (podés usar la fórmula de Pearson o una aproximación).

# EJERCICIO 86
# Dataset de 15 neonatos con columnas:
# nombre, cafeina_si (True/False), eg, peso
# Calculá el peso promedio de los que recibieron cafeína
# vs los que no.

# EJERCICIO 87
# Calculá la mediana del peso al nacer del dataset.

# EJERCICIO 88
# Calculá la desviación estándar del peso al nacer.

# EJERCICIO 89
# Identificá los valores atípicos (outliers) del peso
# usando el rango intercuartílico (IQR).

# EJERCICIO 90
# Creá una función que reciba una lista de pesos y retorne:
# media, mediana, moda, desvío estándar, min, max.

# EJERCICIO 91
# Dataset de 20 neonatos con:
# nombre, vm_dias (días de ventilación), eg, peso
# Calculá el promedio de VM por rango de eg.

# EJERCICIO 92
# Identificá qué neonatos estuvieron más de 7 días con VM
# y calculá su eg promedio.

# EJERCICIO 93
# Creá una tabla de contingencia:
# Filas: pretérmino / término
# Columnas: sepsis_si / sepsis_no
# Contá cuántos hay en cada combinación.

# EJERCICIO 94
# Calculá el riesgo relativo de sepsis en pretérminos
# vs a término.

# EJERCICIO 95
# Dataset de 12 meses con:
# mes, ingresos, egresos, defunciones, dias_cama
# Calculá la tasa de mortalidad mensual.

# EJERCICIO 96
# Calculá la ocupación mensual de la UCIN:
# (dias_cama / (dias_mes * 10 camas)) * 100

# EJERCICIO 97
# Identificá los meses con ocupación > 85%.

# EJERCICIO 98
# Dataset de 30 neonatos con peso diario durante 7 días.
# Calculá la velocidad de crecimiento (g/día) de cada uno.

# EJERCICIO 99
# Clasificá el crecimiento como:
# "lento" < 15 g/día, "adecuado" 15-20, "rápido" > 20

# EJERCICIO 100
# Calculá el porcentaje de neonatos con crecimiento
# lento, adecuado y rápido.

# EJERCICIO 101
# Dataset de Apgar al minuto y a los 5 min de 50 neonatos.
# Calculá el % de neonatos que mejoraron su Apgar.

# EJERCICIO 102
# Identificá los neonatos que tuvieron Apgar1 < 4
# y calculá su Apgar5 promedio.

# EJERCICIO 103
# Dataset con tipo de alimentación al alta:
# seno, fórmula, mixta, sonda
# Contá la frecuencia de cada una y calculá el %.

# EJERCICIO 104
# Creá un histograma conceptual (lista con conteos por rango)
# de los pesos al nacer en rangos de 250g.

# EJERCICIO 105
# Calculá los percentiles 10, 25, 50, 75, 90 del peso al nacer.

# EJERCICIO 106
# Dataset de 20 neonatos con: eg, peso, talla, pc
# Calculá el percentil de peso para cada eg
# (usá tablas de referencia simuladas).

# EJERCICIO 107
# Identificá los PIG (pequeños para edad gestacional):
# peso < percentil 10 para su eg.

# EJERCICIO 108
# Identificá los GIG (grandes para edad gestacional):
# peso > percentil 90 para su eg.

# EJERCICIO 109
# Dataset de 15 neonatos con bilirrubina por día (3 días).
# Calculá la velocidad de ascenso de bilirrubina (mg/dL/día).

# EJERCICIO 110
# Identificá los neonatos que requieren fototerapia
# según la curva de riesgo (bilirrubina > umbral por eg/hora).

# EJERCICIO 111
# Dataset de signos vitales cada hora (24 horas) de un neonato.
# Calculá la variabilidad de la FC (desvío estándar horario).

# EJERCICIO 112
# Identificá episodios de bradicardia (FC < 100 por > 20 seg)
# en la serie de datos.

# EJERCICIO 113
# Dataset de 10 neonatos con:
# nombre, dias_oxigeno, vm_dias, dias_ucin
# Calculá el % del tiempo total con VM y con O2.

# EJERCICIO 114
# Creá un índice de severidad ficticio:
# (vm_dias * 2) + (dias_oxigeno * 1) + (dias_ucin * 0.5)
# Ordená los neonatos por severidad descendente.

# EJERCICIO 115
# Dataset de 50 egresos con: eg, peso, dias_ucin, costo
# Calculá el costo promedio por día de internación.

# EJERCICIO 116
# Identificá las internaciones más costosas y analizá
# qué características tienen (eg, peso).

# EJERCICIO 117
# Dataset de interconsultas por especialidad:
# cardiología, neurología, cirugía, oftalmología, otra
# Calculá la distribución y el top 3 más frecuentes.

# EJERCICIO 118
# Dataset de 30 neonatos con peso semanal (4 semanas).
# Calculá la curva de crecimiento promedio de la cohorte.

# EJERCICIO 119
# Compará la curva de crecimiento de pretérminos vs a término
# y calculá la diferencia semanal.

# EJERCICIO 120
# PROYECTO FINAL:
# Creá un dataset de 50 neonatos con 10 variables cada uno.
# Realizá un análisis completo:
# - Estadísticas descriptivas
# - Agrupaciones por eg, peso, diagnóstico
# - Identificación de factores de riesgo
# - Cálculo de tasas (mortalidad, sepsis, VM)
# - Conclusiones clínicas
# Imprimí un "informe" final con todos los resultados.

"""
