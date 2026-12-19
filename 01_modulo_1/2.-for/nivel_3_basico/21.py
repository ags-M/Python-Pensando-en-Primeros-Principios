# ============================================================
#  EJERCICIO 21 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟠 BUCLES ANIDADOS Y PATRONES
# ============================================================
# ENUNCIADO:
# Imprimir un triángulo rectángulo de asteriscos de 5 filas.
# Salida esperada:
# *
# **
# ***
# ****
# *****
# ============================================================
"""
descomposicion debo imprimir un asterisco y por cada iteracion agrego otro y asi ...

+----------------------+------------------------+--------------------------------------------+
| FORMA                | GENERA                 | POR QUÉ                                    |
+----------------------+------------------------+--------------------------------------------+
| range(6)             | 0, 1, 2, 3, 4, 5       | Un solo argumento = stop. Arranca en 0     |
|                      | (6 números)            | por defecto. Genera 6 valores.             |
+----------------------+------------------------+--------------------------------------------+
| range(1, 6)          | 1, 2, 3, 4, 5          | Dos argumentos = start, stop. El stop      |
|                      | (5 números)            | SIEMPRE es EXCLUSIVO (no se incluye).      |
|                      |                        | Por eso genera 5 valores, no 6.            |
+----------------------+------------------------+--------------------------------------------+

reconocimiento de patrones tengo un rango de 6, for * en range(1, 6)  debe tener un acumulador
suma "" vacio
abrastaccion solo imprime acumulando el * por cada vuelta
algoritmo uso de un bucle for con 5 iteraciones, y suma un asterisco por vuelta en el acumulador suma 
"""
suma = ""                          # Acumulador vacío al inicio
for i in range(1, 6):              # i toma valores: 1, 2, 3, 4, 5
    suma += "*"                    # En cada vuelta, agrego un "*"
    print(suma)                    # Imprimo el acumulador completo

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

"""
+--------------------------+----------------------------------------------------+
| LÍNEA                    | QUÉ HACE                                           |
+--------------------------+----------------------------------------------------+
| suma = ""                | Inicializa el acumulador como cadena VACÍA.        |
|                          | Si pusieras "*", la primera fila tendría 2 *.      |
+--------------------------+----------------------------------------------------+
| for i in range(1, 6):    | range(1, 6) genera los números 1, 2, 3, 4, 5.      |
|                          | 'i' es la variable que cambia en cada vuelta.      |
|                          | El 6 NO se incluye (rango semiabierto).            |
+--------------------------+----------------------------------------------------+
|     suma += "*"          | Equivale a: suma = suma + "*".                     |
|                          | Vuelta 1: "" + "*" → "*"                           |
|                          | Vuelta 2: "*" + "*" → "**"                         |
|                          | Vuelta 3: "**" + "*" → "***"  ...y así.            |
+--------------------------+----------------------------------------------------+
|     print(suma)          | Imprime el ESTADO ACTUAL del acumulador.           |
|                          | Como está DENTRO del for, se ejecuta en cada       |
|                          | vuelta, mostrando el triángulo creciendo.          |
+--------------------------+----------------------------------------------------+
La regla de oro: el segundo argumento (stop) nunca se incluye. 
Es una convención de Python (y de muchos lenguajes) que hace que:
len(lista) == range(len(lista))tenga sentido.

"""
for filas in range(1, 6): #! modo mas sencillo de resolver
    print("*" * filas) 

# ============================================================
#  TRIÁNGULO INVERTIDO (de 5 a 1) | NOVA 🤖
# ============================================================

for filas in range(5, 0, -1):   # start=5, stop=0 (exclusivo), step=-1
    print("*" * filas) #! EJERCICIO resuelto de forma mas sencilla con un multiplicador en print !!!

"""
✅ TRACEO
+-------------------+------------------------------------------------------+
| ITERACIÓN         | VALOR DE 'filas'                                     |
+-------------------+------------------------------------------------------+
| 1                 | 5 → imprime "*****"                                  |
| 2                 | 4 → imprime "****"                                   |
| 3                 | 3 → imprime "***"                                    |
| 4                 | 2 → imprime "**"                                     |
| 5                 | 1 → imprime "*"                                      |
| (fin)             | 0 → NO se incluye (stop es exclusivo). Fin del for.  |
+-------------------+------------------------------------------------------+
"""

#--------------------------------------------
print("-" * 50)
#--------------------------------------------   

# ============================================================
#  TRIÁNGULO INVERTIDO con ACUMULADOR | NOVA 🤖
# ============================================================

suma = "*" * 5                  # Acumulador arranca LLENO: "*****"

for i in range(5):              # 5 iteraciones (0, 1, 2, 3, 4)
    print(suma)                 # Imprimo el estado actual
    suma = suma[:-1]            # Le quito el último carácter

#! 📋 Explicación línea por línea
"""
+----------------------------+----------------------------------------------------+
| LÍNEA                      | QUÉ HACE                                           |
+----------------------------+----------------------------------------------------+
| suma = "*" * 5             | Inicializa el acumulador con 5 asteriscos.         |
|                            | Equivale a escribir suma = "*****".                |
|                            | Es el "punto de partida lleno".                    |
+----------------------------+----------------------------------------------------+
| for i in range(5):         | 5 iteraciones. La variable 'i' no se usa en el     |
|                            | cuerpo, pero controla cuántas vueltas da el bucle. |
+----------------------------+----------------------------------------------------+
|     print(suma)            | Imprime el acumulador ANTES de modificarlo.        |
|                            | Por eso la primera línea tiene 5 asteriscos.       |
+----------------------------+----------------------------------------------------+
|     suma = suma[:-1]       | SLICING: toma todo el string EXCEPTO el último     |
|                            | carácter. Equivale a "quitar uno por la derecha".  |
|                            | "*****"[:-1] → "****"                              |
|                            | "****"[:-1]  → "***"   ...y así.                   |
+----------------------------+----------------------------------------------------+


### TEORICO DE STRING
+----------+------------------+----------------------------------------------+
| OPERADOR | EXISTE EN STR?   | QUÉ HACE                                     |
+----------+------------------+----------------------------------------------+
| +        | ✅ SÍ            | CONCATENACIÓN: "abc" + "d" → "abcd"         |
| +=       | ✅ SÍ            | Equivale a: suma = suma + "*"               |
| *        | ✅ SÍ            | REPETICIÓN: "*" * 5 → "*****"               |
| -        | ❌ NO            | Python NO define resta para strings         |
| -=       | ❌ NO            | Equivale a: suma = suma - "*" → ERROR       |
| /        | ❌ NO            | Python NO define división para strings      |
+----------+------------------+----------------------------------------------+
"""
