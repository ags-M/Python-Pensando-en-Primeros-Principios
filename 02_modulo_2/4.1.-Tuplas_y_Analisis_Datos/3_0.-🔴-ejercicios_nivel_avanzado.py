# ============================================
# BLOQUE 3: AVANZADO — ANÁLISIS DE DATOS COMPLEJO
# Datasets reales, estadísticas avanzadas,
# procesamiento profesional, integradores
# ============================================


# --- EJERCICIO 81 ---
# Dada una tupla de ventas mensuales de un año:
# ventas_2024 = (15000, 18000, 22000, 19000, 25000, 28000, 30000, 27000, 24000, 21000, 26000, 32000)
# calculá:
# - Total anual
# - Promedio mensual
# - Mes con mayor venta (índice)
# - Mes con menor venta (índice)
# - Desviación estándar


# --- EJERCICIO 82 ---
# Dada una tupla de temperaturas horarias de un día (24 valores):
# temps = (18, 17, 16, 15, 15, 16, 18, 20, 22, 24, 26, 28, 29, 30, 30, 29, 28, 26, 24, 22, 20, 19, 18, 17)
# identificá:
# - Hora de temperatura máxima
# - Hora de temperatura mínima
# - Rango térmico (diferencia entre máx y mín)
# - Promedio de las horas con temperatura mayor a 25°C


# --- EJERCICIO 83 ---
# Dada una tupla de calificaciones de 50 alumnos (generá una tupla con valores aleatorios entre 1 y 10):
# notas = (generar 50 valores aleatorios)
# calculá:
# - Promedio general
# - Cantidad de alumnos aprobados (nota >= 7)
# - Cantidad de alumnos desaprobados (nota < 7)
# - Porcentaje de aprobación


# --- EJERCICIO 84 ---
# Dada una tupla de tuplas con datos de empleados:
# empleados = (
#     ("Juan", "Ventas", 45000, 5),
#     ("Ana", "Marketing", 52000, 7),
#     ("Luis", "Ventas", 48000, 6),
#     ("Sofía", "IT", 65000, 8),
#     ("Carlos", "Marketing", 50000, 4),
#     ("María", "IT", 70000, 10)
# )
# donde cada tupla es (nombre, departamento, salario, años_antiguedad)
# calculá el salario promedio por departamento.


# --- EJERCICIO 85 ---
# Con la misma tupla `empleados`, identificá el empleado con mayor salario
# y devolvé una tupla (nombre, departamento, salario).


# --- EJERCICIO 86 ---
# Dada una tupla de tuplas con ventas por vendedor:
# ventas = (
#     ("Vendedor1", (1500, 2300, 1800, 2100)),
#     ("Vendedor2", (2500, 2800, 2200, 2600)),
#     ("Vendedor3", (1800, 1900, 2100, 2000))
# )
# calculá el total vendido por cada vendedor y devolvé una tupla de tuplas (vendedor, total).


# --- EJERCICIO 87 ---
# Dada una tupla de strings con datos CSV simulados:
# datos_csv = (
#     "nombre,edad,ciudad",
#     "Ana,25,Buenos Aires",
#     "Luis,30,Córdoba",
#     "Sofía,28,Rosarios",
#     "Carlos,35,Mendoza"
# )
# parseá los datos y devolvé una tupla de tuplas con la estructura:
# (("Ana", 25, "Buenos Aires"), ("Luis", 30, "Córdoba"), ...)


# --- EJERCICIO 88 ---
# Dada una tupla de números representando tiempos de respuesta de un servidor (en ms):
# tiempos = (120, 150, 180, 200, 95, 300, 110, 140, 160, 190, 250, 130, 170, 220, 105)
# calculá:
# - Tiempo promedio
# - Tiempo máximo
# - Tiempo mínimo
# - Percentil 95 (el valor que deja el 95% de los datos por debajo)


# --- EJERCICIO 89 ---
# Dada una tupla de tuplas con datos de productos:
# productos = (
#     ("P001", "Laptop", 1200, 15),
#     ("P002", "Mouse", 25, 150),
#     ("P003", "Teclado", 80, 75),
#     ("P004", "Monitor", 450, 30),
#     ("P005", "Auriculares", 120, 60)
# )
# donde cada tupla es (id, nombre, precio, stock)
# calculá el valor total del inventario (suma de precio * stock para cada producto).


# --- EJERCICIO 90 ---
# Dada una tupla de strings con logs de un sistema:
# logs = (
#     "2024-01-15 10:30:45 ERROR: Conexión fallida",
#     "2024-01-15 10:31:02 INFO: Reintentando",
#     "2024-01-15 10:31:15 ERROR: Timeout",
#     "2024-01-15 10:32:00 INFO: Conexión establecida",
#     "2024-01-15 10:35:20 WARNING: Latencia alta",
#     "2024-01-15 10:40:10 ERROR: Desconexión"
# )
# contá cuántos errores, warnings e infos hay.


# --- EJERCICIO 91 ---
# Dada una tupla de tuplas con datos de pacientes:
# pacientes = (
#     ("P001", 75, 1.70, 8.5),
#     ("P002", 68, 1.65, 7.2),
#     ("P003", 82, 1.80, 9.1),
#     ("P004", 70, 1.75, 8.0),
#     ("P005", 90, 1.68, 9.5)
# )
# donde cada tupla es (id, peso_kg, altura_m, glucemia)
# calculá el IMC de cada paciente (peso / altura^2) y devolvé una tupla de tuplas (id, imc).


# --- EJERCICIO 92 ---
# Dada una tupla de números representando calificaciones de 100 alumnos:
# (generá una tupla con 100 valores aleatorios entre 1 y 10)
# agrupá las calificaciones en rangos:
# - 1-3: "Deficiente"
# - 4-6: "Regular"
# - 7-8: "Bueno"
# - 9-10: "Excelente"
# devolvé una tupla con la cantidad de alumnos en cada rango.


# --- EJERCICIO 93 ---
# Dada una tupla de tuplas con datos de ventas trimestrales:
# ventas_trimestrales = (
#     ("Q1", (15000, 18000, 22000)),
#     ("Q2", (19000, 25000, 28000)),
#     ("Q3", (30000, 27000, 24000)),
#     ("Q4", (21000, 26000, 32000))
# )
# calculá el total por trimestre y devolvé una tupla de tuplas (trimestre, total).


# --- EJERCICIO 94 ---
# Dada una tupla de strings con direcciones de email:
# emails = ("usuario1@dominio.com", "test@site.org", "admin@mail.net", "info@empresa.com.ar")
# extraé los dominios únicos y devolvé una tupla con ellos (sin repetidos).


# --- EJERCICIO 95 ---
# Dada una tupla de tuplas con datos de películas:
# peliculas = (
#     ("Pelicula1", 2020, 8.5, 1500000),
#     ("Pelicula2", 2019, 7.8, 2300000),
#     ("Pelicula3", 2021, 9.2, 1800000),
#     ("Pelicula4", 2018, 6.5, 3200000),
#     ("Pelicula5", 2022, 8.9, 2100000)
# )
# donde cada tupla es (nombre, año, rating, recaudacion)
# devolvé una tupla con las películas ordenadas por rating (mayor a menor).


# --- EJERCICIO 96 ---
# Dada una tupla de números representando precios de acciones durante 30 días:
# (generá una tupla con 30 valores aleatorios entre 100 y 200)
# calculá:
# - Precio promedio
# - Volatilidad (desviación estándar)
# - Día de precio máximo
# - Día de precio mínimo
# - Tendencia (diferencia entre último y primer precio)


# --- EJERCICIO 97 ---
# Dada una tupla de tuplas con datos de estudiantes y sus notas en 3 materias:
# estudiantes = (
#     ("Ana", (8, 9, 7)),
#     ("Luis", (6, 7, 8)),
#     ("Sofía", (10, 9, 10)),
#     ("Carlos", (5, 6, 7)),
#     ("María", (9, 8, 9))
# )
# calculá el promedio general de la clase (promedio de todos los promedios individuales).


# --- EJERCICIO 98 ---
# Dada una tupla de strings con textos:
# textos = (
#     "Python es un lenguaje de programación",
#     "Python es poderoso y versátil",
#     "Me gusta programar en Python",
#     "Python es genial"
# )
# contá cuántas veces aparece la palabra "Python" en total.


# --- EJERCICIO 99 ---
# Dada una tupla de tuplas con datos de ciudades:
# ciudades = (
#     ("Buenos Aires", 3000000, 25.5),
#     ("Córdoba", 1500000, 28.3),
#     ("Rosario", 1200000, 26.8),
#     ("Mendoza", 900000, 24.2),
#     ("La Plata", 700000, 23.9)
# )
# donde cada tupla es (nombre, poblacion, temperatura_promedio)
# devolvé una tupla con las ciudades ordenadas por población (mayor a menor).


# --- EJERCICIO 100 ---
# Dada una tupla de números representando ventas diarias de un mes (30 valores):
# (generá una tupla con 30 valores aleatorios entre 1000 y 5000)
# calculá:
# - Total del mes
# - Promedio diario
# - Días con ventas por encima del promedio
# - Días con ventas por debajo del promedio


# --- EJERCICIO 101 ---
# Dada una tupla de tuplas con datos de pacientes y sus signos vitales:
# pacientes_ucin = (
#     ("P001", (72, 120, 36.5, 98)),
#     ("P002", (68, 115, 37.2, 96)),
#     ("P003", (80, 130, 36.8, 99)),
#     ("P004", (75, 125, 37.0, 97)),
#     ("P005", (70, 118, 36.6, 95))
# )
# donde cada tupla es (id, (fc, pa, temp, sat_oxigeno))
# identificá qué pacientes tienen temperatura mayor a 37°C (posible fiebre).


# --- EJERCICIO 102 ---
# Dada una tupla de strings con datos de productos en formato JSON simulado:
# productos_json = (
#     '{"id": 1, "nombre": "Laptop", "precio": 1200}',
#     '{"id": 2, "nombre": "Mouse", "precio": 25}',
#     '{"id": 3, "nombre": "Teclado", "precio": 80}'
# )
# parseá cada string y devolvé una tupla de tuplas con (id, nombre, precio).


# --- EJERCICIO 103 ---
# Dada una tupla de tuplas con datos de empleados y sus proyectos:
# empleados_proyectos = (
#     ("Juan", ("P1", "P2", "P3")),
#     ("Ana", ("P2", "P4")),
#     ("Luis", ("P1", "P3", "P5")),
#     ("Sofía", ("P2", "P4", "P6")),
#     ("Carlos", ("P1", "P5"))
# )
# contá cuántos empleados trabajan en cada proyecto.


# --- EJERCICIO 104 ---
# Dada una tupla de números representando tiempos de ejecución de un algoritmo (en segundos):
# tiempos = (0.5, 1.2, 0.8, 1.5, 2.1, 0.9, 1.1, 1.8, 0.7, 1.3)
# calculá el tiempo promedio y eliminá los outliers (valores fuera de promedio ± 2 * desviación estándar).


# --- EJERCICIO 105 ---
# Dada una tupla de tuplas con datos de ventas por región:
# ventas_region = (
#     ("Norte", (15000, 18000, 22000, 19000)),
#     ("Sur", (12000, 14000, 16000, 13000)),
#     ("Este", (20000, 23000, 25000, 22000)),
#     ("Oeste", (18000, 21000, 24000, 20000))
# )
# calculá el total por región y devolvé una tupla de tuplas (region, total).


# --- EJERCICIO 106 ---
# Dada una tupla de strings con frases:
# frases = (
#     "El rápido zorro marrón salta sobre el perro perezoso",
#     "Python es un lenguaje de programación poderoso",
#     "La inteligencia artificial está cambiando el mundo",
#     "El aprendizaje automático es fascinante"
# )
# devolvé una tupla con la cantidad de palabras de cada frase.


# --- EJERCICIO 107 ---
# Dada una tupla de tuplas con datos de alumnos y sus asistencias:
# asistencias = (
#     ("Ana", (1, 1, 1, 0, 1, 1, 1, 1, 0, 1)),
#     ("Luis", (1, 1, 0, 1, 1, 1, 1, 1, 1, 1)),
#     ("Sofía", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
#     ("Carlos", (0, 1, 1, 1, 0, 1, 1, 0, 1, 1)),
#     ("María", (1, 1, 1, 1, 1, 0, 1, 1, 1, 1))
# )
# donde 1 = presente, 0 = ausente
# calculá el porcentaje de asistencia de cada alumno.


# --- EJERCICIO 108 ---
# Dada una tupla de números representando calificaciones de un curso:
# notas = (8, 7, 9, 6, 10, 8, 7, 9, 8, 7, 6, 9, 10, 8, 7, 9, 8, 7, 6, 9)
# generá un histograma simple (contá cuántas veces aparece cada calificación del 1 al 10).


# --- EJERCICIO 109 ---
# Dada una tupla de tuplas con datos de productos y sus ventas mensuales:
# productos_ventas = (
#     ("P001", (150, 180, 200, 220, 250, 280)),
#     ("P002", (80, 90, 100, 110, 120, 130)),
#     ("P003", (200, 220, 240, 260, 280, 300)),
#     ("P004", (120, 140, 160, 180, 200, 220)),
#     ("P005", (90, 100, 110, 120, 130, 140))
# )
# calculá la tendencia de cada producto (diferencia entre último y primer mes)
# e identificá cuál tiene la mayor tendencia positiva.


# --- EJERCICIO 110 ---
# Dada una tupla de strings con datos de usuarios en formato:
# "usuario:edad:ciudad:puntaje"
# datos = (
#     "ana:25:buenos_aires:85",
#     "luis:30:cordoba:92",
#     "sofia:28:rosario:78",
#     "carlos:35:mendoza:88",
#     "maria:22:la_plata:95"
# )
# parseá los datos y devolvé una tupla de tuplas con la estructura:
# (("ana", 25, "buenos_aires", 85), ...)


# --- EJERCICIO 111 ---
# Dada una tupla de tuplas con datos de pacientes y sus mediciones:
# pacientes = (
#     ("P001", ((1, 120), (2, 118), (3, 122), (4, 119), (5, 121))),
#     ("P002", ((1, 115), (2, 117), (3, 116), (4, 118), (5, 115))),
#     ("P003", ((1, 130), (2, 128), (3, 132), (4, 129), (5, 131)))
# )
# donde cada tupla es (id, ((dia, presion), ...))
# calculá la presión promedio de cada paciente.


# --- EJERCICIO 112 ---
# Dada una tupla de números representando temperaturas de 365 días:
# (generá una tupla con 365 valores aleatorios entre 10 y 35)
# agrupá por estaciones (asumiendo: verano=días 1-90, otoño=91-180, invierno=181-270, primavera=271-365)
# y calculá el promedio de temperatura por estación.


# --- EJERCICIO 113 ---
# Dada una tupla de tuplas con datos de empleados:
# empleados = (
#     ("E001", "Juan", "Ventas", 45000, 5),
#     ("E002", "Ana", "Marketing", 52000, 7),
#     ("E003", "Luis", "Ventas", 48000, 6),
#     ("E004", "Sofía", "IT", 65000, 8),
#     ("E005", "Carlos", "Marketing", 50000, 4),
#     ("E006", "María", "IT", 70000, 10),
#     ("E007", "Pedro", "Ventas", 47000, 5),
#     ("E008", "Laura", "IT", 68000, 9)
# )
# generá un reporte con formato de tabla mostrando:
# - Departamento
# - Cantidad de empleados
# - Salario promedio
# - Antigüedad promedio


# --- EJERCICIO 114 ---
# Dada una tupla de strings con datos de ventas en formato:
# "fecha:producto:cantidad:precio_unitario"
# ventas = (
#     "2024-01-15:P001:10:100",
#     "2024-01-15:P002:5:50",
#     "2024-01-16:P001:8:100",
#     "2024-01-16:P003:12:75",
#     "2024-01-17:P002:7:50",
#     "2024-01-17:P001:15:100"
# )
# calculá el total vendido por producto.


# --- EJERCICIO 115 ---
# Dada una tupla de tuplas con datos de estudiantes y sus notas en múltiples materias:
# estudiantes = (
#     ("Ana", ("Matemática", 9), ("Física", 8), ("Química", 7)),
#     ("Luis", ("Matemática", 7), ("Física", 6), ("Química", 8)),
#     ("Sofía", ("Matemática", 10), ("Física", 9), ("Química", 10)),
#     ("Carlos", ("Matemática", 6), ("Física", 7), ("Química", 5)),
#     ("María", ("Matemática", 8), ("Física", 9), ("Química", 8))
# )
# calculá el promedio por materia.


# --- EJERCICIO 116 ---
# Dada una tupla de números representando tiempos de carga de una página web (en ms):
# tiempos = (1200, 1500, 1800, 2100, 950, 3000, 1100, 1400, 1600, 1900, 2500, 1300, 1700, 2200, 1050)
# calculá:
# - Tiempo promedio
# - Percentil 50 (mediana)
# - Percentil 90
# - Percentil 95


# --- EJERCICIO 117 ---
# Dada una tupla de tuplas con datos de productos y sus reseñas:
# productos = (
#     ("P001", (4, 5, 4, 3, 5)),
#     ("P002", (3, 4, 3, 4, 3)),
#     ("P003", (5, 5, 5, 4, 5)),
#     ("P004", (2, 3, 2, 3, 2)),
#     ("P005", (4, 4, 5, 4, 4))
# )
# calculá el rating promedio de cada producto e identificá el mejor valorado.


# --- EJERCICIO 118 ---
# Dada una tupla de strings con datos de transacciones bancarias:
# transacciones = (
#     "2024-01-15:Depósito:1500",
#     "2024-01-16:Retiro:500",
#     "2024-01-17:Depósito:2000",
#     "2024-01-18:Retiro:800",
#     "2024-01-19:Depósito:1200",
#     "2024-01-20:Retiro:300"
# )
# calculá el balance final (suma de depósitos - suma de retiros).


# --- EJERCICIO 119 ---
# Dada una tupla de tuplas con datos de ciudades y sus estadísticas:
# ciudades = (
#     ("Buenos Aires", 3000000, 25.5, 1200),
#     ("Córdoba", 1500000, 28.3, 800),
#     ("Rosario", 1200000, 26.8, 950),
#     ("Mendoza", 900000, 24.2, 700),
#     ("La Plata", 700000, 23.9, 600)
# )
# donde cada tupla es (nombre, poblacion, temp_promedio, precipitacion_anual)
# generá un reporte completo con:
# - Ciudad más poblada
# - Ciudad con mayor temperatura promedio
# - Ciudad con menor precipitación
# - Promedio general de temperatura


# --- EJERCICIO 120 ---
# INTEGRADOR FINAL:
# Dada una tupla de tuplas con datos completos de una empresa:
# empresa = (
#     ("Empleado1", "Ventas", 45000, 5, (8, 9, 7, 8, 9)),
#     ("Empleado2", "Marketing", 52000, 7, (9, 8, 9, 10, 9)),
#     ("Empleado3", "IT", 65000, 8, (10, 9, 10, 9, 10)),
#     ("Empleado4", "Ventas", 48000, 6, (7, 8, 7, 8, 7)),
#     ("Empleado5", "Marketing", 50000, 4, (8, 7, 8, 9, 8)),
#     ("Empleado6", "IT", 70000, 10, (10, 10, 9, 10, 10))
# )
# donde cada tupla es (nombre, departamento, salario, años_antiguedad, calificaciones_trimestrales)
# generá un reporte completo que incluya:
# - Salario promedio por departamento
# - Empleado con mejor promedio de calificaciones
# - Antigüedad promedio general
# - Total de masa salarial
# - Departamento con mayor masa salarial