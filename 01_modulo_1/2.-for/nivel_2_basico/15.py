# ============================================================
#  EJERCICIO 15 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Recorrer una lista de números y calcular su promedio y 
# la cantidad de numeros en la lista.
# ============================================================

"""
Metacognicion 
+---------------------------+----------------------------------------------------------+
| FASE                      | APLICACIÓN AL PROMEDIO DE TEMPERATURA EN UCIN            |
+---------------------------+----------------------------------------------------------+
| 1. Descomposición         | 1. Recibir la lista de los numeros                       |
|                           | 2. Inicializar un acumulador (suma) y un contador.       |
|                           | 3. Recorrer cada numero de la lista y sumarlos.                  |
|                           | 4. Dividir la suma total entre la cantidad de registros. |
+---------------------------+----------------------------------------------------------+
| 2. Reconocimiento de      | Es el mismo patrón lógico que calcular el promedio de    |
|    Patrones               | las notas de un estudiante de toda la carrera            |
+---------------------------+----------------------------------------------------------+
| 3. Abstracción            |                                                          |
|                           | Solo nos importa el valor numérico (float) de la temp.   |
+---------------------------+----------------------------------------------------------+
| 4. Diseño de Algoritmos   | suma = 0                                                 |
|                           | conteo = 0                                               |
|                           | para cada  en numero de la lista numeros:                |
|                           |     suma = suma + temp                                   |
|                           |     conteo = conteo + 1                                  |
|                           | promedio = suma / conteo 
_______________________________________________________________________________________
"""

numeros = [10, 20, 30, 40, 50, 60, 70, 80, 100]
suma = 0
conteo = 0

for numero in numeros:
    suma += numero
    conteo += 1
    promedio = round((suma / conteo), 2)
print(f"La cantidad de numeros en la lista es de {conteo} y el promedio es de: {promedio}")