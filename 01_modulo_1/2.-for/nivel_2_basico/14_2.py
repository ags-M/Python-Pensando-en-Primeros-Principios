# ============================================================
#  EJERCICIO 14_2 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 promedio 
# ============================================================
# ENUNCIADO:
# Se tiene una lista con temperaturas averiguar el promedio
# ============================================================

temperaturas = [36.5, 37.2, 35.8, 36.9, 37.5]

"""
+---------------------------+----------------------------------------------------------+
| FASE                      | APLICACIÓN AL PROMEDIO DE TEMPERATURA EN UCIN            |
+---------------------------+----------------------------------------------------------+
| 1. Descomposición         | 1. Recibir la lista de temperaturas.                     |
|                           | 2. Inicializar un acumulador (suma) y un contador.       |
|                           | 3. Recorrer cada temperatura y sumarla.                  |
|                           | 4. Dividir la suma total entre la cantidad de registros. |
+---------------------------+----------------------------------------------------------+
| 2. Reconocimiento de      | Es el mismo patrón lógico que calcular el promedio de    |
|    Patrones               | volumen de leche ingerido por turno o la FC media.       |
+---------------------------+----------------------------------------------------------+
| 3. Abstracción            | Ignoramos el nombre del RN, su peso, la hora o la incub. |
|                           | Solo nos importa el valor numérico (float) de la temp.   |
+---------------------------+----------------------------------------------------------+
| 4. Diseño de Algoritmos   | suma = 0                                                 |
|                           | conteo = 0                                               |
|                           | para cada temp en lista_temperaturas:                    |
|                           |     suma = suma + temp                                   |
|                           |     conteo = conteo + 1                                  |
|                           | promedio = suma / conteo 
_______________________________________________________________________________________
"""
"""
+--------------------------+--------------------------------------------------+
| UBICACIÓN                | QUÉ PASA                                         |
+--------------------------+--------------------------------------------------+
| ANTES del for (correcto) | suma arranca en 0 UNA SOLA VEZ. Cada vuelta      |
|                          | del bucle SE SUMA al valor anterior.             |
+--------------------------+--------------------------------------------------+
| DENTRO del for (error)   | En cada vuelta, suma VUELVE A 0. El acumulador   |
|                          | "olvida" todo. Al final, solo queda la última    |
|                          | temperatura.                                     |
+--------------------------+--------------------------------------------------+

"""
"""
El acumulador necesita memoria entre iteraciones, y esa memoria se construye declarando 
 la variable fuera del bucle.   
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

temperaturas = [36.5, 37.2, 35.8, 36.9, 37.5]
suma = 0
conteo = 0
for temp_neo in temperaturas:
    suma += temp_neo
    conteo += 1
promedio = round(suma / conteo, 1) #! fuera del bucle for - PARA EVITAR ITERACION -
print(f"El promedio de las {conteo} temperaturas es: {promedio}")

"""
+--------------------------+--------------------------------+-----------------------------+
| SITUACIÓN                | VECES QUE SE EJECUTA           | RESULTADO FINAL             |
| promedio = suma / conteo | promedio = suma / conteo       |                             |
+--------------------------+--------------------------------+-----------------------------+
| Tu código ORIGINAL       | 5 veces (una por cada RN)      | Correcto, pero INEFICIENTE. |
| (dentro del for)         |                                | Recalcula 5 veces lo mismo. |
+--------------------------+--------------------------------+-----------------------------+
| Tu código CORREGIDO      | 1 vez (al salir del for)       | Correcto y EFICIENTE.       |
| (fuera del for)          |                                | Calcula una sola vez.       |
+--------------------------+--------------------------------+-----------------------------+
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
"""
TOMEMOS EN CUENTA ESTO QUE SIGUE:
"""
"""
+--------+---------------------------+----------------------------------------+
| ERROR  | QUÉ PASA                  | SÍNTOMA CLÍNICO                        |
+--------+---------------------------+----------------------------------------+
| 1      | Si temperaturas = [VACIA],| NameError: name 'promedio' is not      |
|        | el for NUNCA se ejecuta.  | defined (porque promedio jamás se      |
|        | La variable `promedio`    | creó). Si estuviera fuera del for,     |
|        | nunca se crea.            | sería ZeroDivisionError: 0/0.          |
+--------+---------------------------+----------------------------------------+
| 2      | `promedio = suma/conteo`  | Ineficiente: recalcula el promedio en  |
|        | está DENTRO del bucle.    | CADA iteración. Solo necesita          |
|        |                           | calcularse UNA VEZ, al final.          |
+--------+---------------------------+----------------------------------------+
"""
"""
💊 Solución con Protección (Manejo de Errores) VEAMOS LA SOLUCION
"""

temperaturas = []  # Caso crítico: lista vacía
suma = 0
conteo = 0

for temp_neo in temperaturas:
    suma += temp_neo
    conteo += 1

# 🛡️ GUARDIA CLÍNICA: verificar antes de dividir
if conteo == 0:
    print("No hay temperaturas registradas. Revise el monitor.")
else:
    promedio = round(suma / conteo, 1)
    print(f"El promedio de las {conteo} temperaturas es: {promedio}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------