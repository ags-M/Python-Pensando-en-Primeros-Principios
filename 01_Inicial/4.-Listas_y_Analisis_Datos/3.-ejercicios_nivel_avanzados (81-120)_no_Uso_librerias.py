"""
# ============================================================
# ANÁLISIS DE DATOS - NIVEL AVANZADO (Ejercicios 81 al 120)
# UCIN - SOLO PYTHON PURO (sin pandas, sin librerías externas)
# ============================================================
# Estructura base para los datasets: lista de diccionarios
# Ejemplo: [{"nombre": "Lucas", "eg": 32, "peso": 1800}, ...]

# =========================
# BLOQUE A: DATASETS Y ESTADÍSTICA DESCRIPTIVA
# =========================

# EJERCICIO 81
# Creá un dataset de 10 neonatos como lista de diccionarios:
# claves: nombre, eg, peso, apgar1, apgar5, dias_ucin
# Escribí una función "estadisticas(lista_valores)" que retorne
# un diccionario con: media, mediana, moda, min, max, rango.

# EJERCICIO 82
# Aplicá la función anterior al peso de los 10 neonatos
# e imprimí el reporte completo.

# EJERCICIO 83
# Escribí una función "desvio_estandar(lista)" que calcule
# el desvío estándar poblacional manualmente (sin math.sqrt,
# usá ** 0.5).

# EJERCICIO 84
# Calculá el desvío estándar de los pesos del dataset.

# EJERCICIO 85
# Escribí una función "percentil(lista, p)" que retorne
# el percentil p (0-100) de una lista ordenada,
# usando interpolación lineal simple.

# EJERCICIO 86
# Calculá los percentiles 10, 25, 50, 75, 90 del peso al nacer.

# EJERCICIO 87
# Escribí una función "detectar_outliers_iqr(lista)" que:
# - calcule Q1, Q3, IQR
# - retorne los valores fuera de [Q1 - 1.5*IQR, Q3 + 1.5*IQR]

# EJERCICIO 88
# Aplicá la función al peso del dataset e imprimí los outliers.

# =========================
# BLOQUE B: AGRUPACIONES Y FILTROS AVANZADOS
# =========================

# EJERCICIO 89
# Escribí una función "agrupar_por_rango(dataset, campo, rangos)"
# donde rangos es una lista de tuplas: [("extremo", 0, 27),
# ("muy_pt", 28, 31), ("pt", 32, 36), ("termino", 37, 50)]
# Retorná un diccionario {rango: [lista de neonatos]}.

# EJERCICIO 90
# Agrupá los neonatos por rango de eg y contá cuántos hay
# en cada grupo.

# EJERCICIO 91
# Calculá el peso promedio de cada grupo de eg.

# EJERCICIO 92
# Escribí una función "filtrar(dataset, condicion)" donde
# condicion es una función lambda. Filtrá los pretérminos
# con peso < 1500g.

# EJERCICIO 93
# Filtrá los neonatos con Apgar1 < 7 Y Apgar5 >= 8
# (los que "recuperaron").

# EJERCICIO 94
# Ordená el dataset por peso ascendente usando el algoritmo
# bubble sort (sin usar .sort() ni sorted()).

# EJERCICIO 95
# Implementá búsqueda binaria para encontrar un neonato
# por peso en el dataset ordenado.

# =========================
# BLOQUE C: ANÁLISIS CLÍNICO EPIDEMIOLÓGICO
# =========================

# EJERCICIO 96
# Creá un dataset de 20 neonatos con:
# nombre, eg, pretérmino (bool), sepsis (bool)
# Construí una tabla de contingencia manual:
#              sepsis_si  sepsis_no
# pretérmino      a          b
# término         c          d

# EJERCICIO 97
# Calculá el Riesgo Relativo (RR) de sepsis en pretérminos:
# RR = [a/(a+b)] / [c/(c+d)]

# EJERCICIO 98
# Calculá el Odds Ratio (OR):
# OR = (a*d) / (b*c)

# EJERCICIO 99
# Calculá la Tasa de Mortalidad Neonatal:
# (defunciones / nacidos_vivos) * 1000
# Usá un dataset mensual de 12 meses.

# EJERCICIO 100
# Calculá la Tasa de Sepsis Temprana vs Tardía
# (dataset con campo tipo_sepsis: "temprana", "tardía", None).

# =========================
# BLOQUE D: SERIES TEMPORALES Y CRECIMIENTO
# =========================

# EJERCICIO 101
# Dataset de pesos diarios de 1 neonato durante 14 días:
# pesos = [1500, 1510, 1515, 1525, 1540, 1550, 1565, 1580,
#          1595, 1610, 1625, 1640, 1660, 1680]
# Calculá la velocidad de crecimiento diaria (g/día).

# EJERCICIO 102
# Calculá la velocidad de crecimiento PROMEDIO de la serie.

# EJERCICIO 103
# Identificá los días con crecimiento negativo
# (el neonato perdió peso respecto al día anterior).

# EJERCICIO 104
# Aplicá un "promedio móvil de 3 días" a la serie de pesos
# para suavizar la curva.

# EJERCICIO 105
# Dataset de bilirrubinas en 5 días:
# bili = [5, 8, 11, 13, 14]
# Calculá la velocidad de ascenso (mg/dL/día) y detectá
# si supera 0.2 mg/dL/h (umbral de fototerapia).

# =========================
# BLOQUE E: CORRELACIÓN Y REGRESIÓN SIMPLE
# =========================

# EJERCICIO 106
# Escribí una función "correlacion_pearson(x, y)" que calcule
# el coeficiente r de Pearson manualmente:
# r = Σ((xi-x̄)(yi-ȳ)) / √(Σ(xi-x̄)² * Σ(yi-ȳ)²)

# EJERCICIO 107
# Calculá la correlación entre eg y peso al nacer.

# EJERCICIO 108
# Escribí una función "regresion_lineal(x, y)" que retorne
# pendiente (m) e intercepto (b) de la recta y = mx + b
# usando mínimos cuadrados.

# EJERCICIO 109
# Usá la regresión para predecir el peso de un neonato
# con eg = 34 semanas.

# EJERCICIO 110
# Calculá el R² (coeficiente de determinación) para evaluar
# qué tan bien ajusta la recta.

# =========================
# BLOQUE F: SIMULACIONES Y PROBABILIDAD
# =========================

# EJERCICIO 111
# Simulá 100 partos con probabilidad de pretérmino = 10%.
# Usá el módulo random (random.random() < 0.1).
# Contá cuántos fueron pretérminos.

# EJERCICIO 112
# Simulá 1000 nacimientos y calculá la distribución de pesos
# (media=3200g, desvío=450g) usando random.gauss().

# EJERCICIO 113
# Estimá la probabilidad de que un neonato pese < 2500g
# con la simulación anterior.

# EJERCICIO 114
# Simulá la evolución de 10 neonatos con crecimiento diario
# aleatorio (media 20g, desvío 5g) durante 14 días.

# EJERCICIO 115
# Calculá el % de neonatos que alcanzaron 2000g al día 14
# en la simulación anterior.

# =========================
# BLOQUE G: ALGORITMOS DE BÚSQUEDA Y ORDENAMIENTO
# =========================

# EJERCICIO 116
# Implementá el algoritmo de ordenamiento "selection sort"
# para ordenar una lista de pesos.

# EJERCICIO 117
# Implementá "insertion sort" para ordenar por eg.

# EJERCICIO 118
# Buscá el segundo peso más bajo sin usar sort()
# (recorrido lineal con dos variables: min1 y min2).

# =========================
# BLOQUE H: PROYECTO INTEGRADOR
# =========================

# EJERCICIO 119
# PROYECTO FINAL - PARTE 1:
# Generá un dataset de 50 neonatos con 10 variables cada uno:
# nombre, eg, peso, talla, pc, apgar1, apgar5, sexo,
# dias_ucin, diagnostico_principal
# Usá random para generar datos coherentes
# (ej: pretérminos con menor peso, etc).

# EJERCICIO 120
# PROYECTO FINAL - PARTE 2:
# Sobre el dataset anterior, generá un INFORME COMPLETO que imprima:
# a) Estadísticas descriptivas de peso, eg, días UCIN
# b) Percentiles 10, 25, 50, 75, 90 de peso
# c) Outliers detectados por IQR
# d) Agrupación por rango de eg con conteo y peso promedio
# e) Tabla de contingencia pretérmino/término vs sepsis
# f) Riesgo Relativo y Odds Ratio de sepsis
# g) Correlación entre eg y peso
# h) Predicción de peso para eg=32 usando regresión
# i) Top 3 diagnósticos más frecuentes
# j) Conclusión clínica en 3 líneas
# Todo esto usando SOLO Python puro (sin pandas, sin numpy).

"""
