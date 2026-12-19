# ============================================================
#  EJERCICIO 20 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Recorrer una tupla de meses e imprimir los que tienen 31 días.
# ============================================================
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
meses_31 = ("Enero", "Marzo", "Mayo", "Julio", "Agosto", "Octubre", "Diciembre")

for mes in meses_31:
    print(mes)

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
"""
Si quisieras mostrar cada mes numerado (1. Enero, 2. Marzo, ...), 
¿qué función nativa de Python usarías junto al for?

La función nativa es enumerate(). Te devuelve pares (índice, valor) en cada iteración.

+---------------------------+----------------------------------------------------+
| COMPONENTE                | QUÉ HACE                                           |
+---------------------------+----------------------------------------------------+
| enumerate(coleccion)      | Devuelve tuplas (0, elem0), (1, elem1), ...        |
|                           | El índice arranca en 0 por defecto.                |
+---------------------------+----------------------------------------------------+
| enumerate(coleccion,      | Cambia el inicio del índice. En este caso          |
|   start=1)                | arranca en 1 para mostrar "1. Enero" en vez        |
|                           | de "0. Enero".                                     |
+---------------------------+----------------------------------------------------+
| indice, mes in ...        | Desempaquetado de tupla: cada par (i, v) se        |
|                           | asigna a dos variables separadas.                  |
+---------------------------+----------------------------------------------------+
"""
meses_31 = ("Enero", "Marzo", "Mayo", "Julio", "Agosto", "Octubre", "Diciembre")

for indice, mes in enumerate (meses_31, start=1): #!aca se produce desempaquetar
    print(f"{indice}. {mes}")
""""
¿Qué pasa si escribís for mes in enumerate(meses_31): (sin desempaquetar)? 
¿Qué tipo de dato recibe mes en cada vuelta?

Si escribís for mes in enumerate(meses_31): sin desempaquetar, 
la variable mes recibe una tupla en cada iteración: (índice, valor) por que usas enumerate.

"""
meses_31 = ("Enero", "Marzo", "Mayo", "Julio", "Agosto", "Octubre", "Diciembre")
for mes in enumerate(meses_31): #! no pusiste for indice, mes 
    print(mes)
"""
SALIDA DEL PRINT
(0, 'Enero')
(1, 'Marzo')
(2, 'Mayo')
(3, 'Julio')
(4, 'Agosto')
(5, 'Octubre')
(6, 'Diciembre')
El tipo de dato de mes es tuple. Podés verificarlo con print(type(mes)).

📦 ¿Qué es "desempaquetar" (unpacking)?

Desempaquetar es tomar los elementos de una secuencia (tupla, lista) y asignarlos a 
variables individuales, en una sola línea.
Ejemplo mínimo

# Sin desempaquetar
coordenada = (10, 20)
print(coordenada)        # (10, 20) — una sola tupla
print(coordenada[0])     # 10 — accedés por índice

# Con desempaquetar
x, y = (10, 20)
print(x)                 # 10
print(y)                 # 20

La regla es simple: la cantidad de variables a la izquierda debe coincidir 
con la cantidad de elementos de la secuencia a la derecha.

🔄 Aplicado a enumerate()

+-------------------------------------------+-------------------------------------------------+
| FORMA                                     | QUÉ RECIBE LA VARIABLE EN CADA VUELTA           |
+-------------------------------------------+-------------------------------------------------+
| for mes in enumerate(meses_31):           | mes = (0, 'Enero')                              |
| (sin desempaquetar)                       | Una tupla completa. Hay que usar mes[0] y       |
|                                           | mes[1] para acceder a índice y valor.           |
+-------------------------------------------+-------------------------------------------------+
| for indice, mes in enumerate(meses_31):   | indice = 0                                      |
| (con desempaquetar)                       | mes = 'Enero'                                   |
|                                           | Dos variables separadas. Acceso directo.        |
+-------------------------------------------+-------------------------------------------------+
"""
meses_31 = ("Enero", "Marzo", "Mayo")

# Opción A: sin desempaquetar
for mes in enumerate(meses_31):
    print(f"{mes[0]}. {mes[1]}")   # Acceso por índice, feo

# Opción B: con desempaquetar
for indice, mes in enumerate(meses_31):
    print(f"{indice}. {mes}")      # Acceso directo, limpio
"""
Ambas producen la misma salida, pero la Opción B es la forma pythonic 
(la que usan los programadores con experiencia).

"""
"""
TEORICO 

+---------------------------+----------------------------------------------------+
| CONCEPTO                  | EXPLICACIÓN                                        |
+---------------------------+----------------------------------------------------+
| Desempaquetado            | Opera sobre cualquier SECUENCIA o ITERABLE.        |
|                           | No es exclusivo de tuplas.                         |
+---------------------------+----------------------------------------------------+
| Secuencias en Python      | list, tuple, str, range, bytes... todas son        |
|                           | secuencias. Todas se pueden desempaquetar.         |
+---------------------------+----------------------------------------------------+
| Regla única               | Cantidad de variables = cantidad de elementos.     |
|                           | El tipo de contenedor (lista/tupla) no importa.    |
|                                                                                |
| ejemplo de error ver que a, b = (1, 2, 3) NO TIENE LA MISMA CANTIDAD DE VARIABLES Y DE ELEMENTOS
|     SALIDA   ValueError: too many values to unpack (expected 2)                |
+---------------------------+----------------------------------------------------+
| COMPONENTE DEL ERROR      | SIGNIFICADO                                        |
+---------------------------+----------------------------------------------------+
| ValueError                | Tipo de error: el VALOR no es el esperado.         |
|                           | (No es un error de sintaxis ni de tipo).           |
+---------------------------+----------------------------------------------------+
| too many values           | La secuencia tiene MÁS elementos de los que        |
|                           | declaraste a la izquierda del =.                   |
+---------------------------+----------------------------------------------------+
| (expected 2)              | Declaraste 2 variables (a, b) pero la tupla        |
|                           | tiene 3 elementos.                                 |
+---------------------------+----------------------------------------------------+
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------