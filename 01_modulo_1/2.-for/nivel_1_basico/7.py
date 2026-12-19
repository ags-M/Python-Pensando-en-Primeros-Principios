# ============================================================
#  EJERCICIO 07 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Calcular el producto (factorial) de los números del 1 al 5.
# ============================================================

#? FACTORIAL DE UN NUMERO IMPLICA multiplicar 1x1, 1x2 , 2x3, 6x4, 24x5 
#? FACTORIAL DE 5 es = 5!
#! es lo que se llama ACUMULADOR POR MULTIPLICACION
"""
HAY dos formas de recorrer los números los numeros en el bucle for:

for numero in range(1, 6):   #* del 1 al 5 inclusive
for numero in range(5, 0, -1):   #* del 5 al 1 inclusive, bajando de a 1   
👉 Dato: matemáticamente da lo mismo (la multiplicación es conmutativa), pero el traceo se ve distinto.

================================================================================
TRACEO: Factorial de 5 (5!)
ENUNCIADO: Calcular 5! = 5 x 4 x 3 x 2 x 1
================================================================================

CÓDIGO (completar después de resolverlo):
    factorial = 1 
    for numero in range(1, 6):
        factorial *= numero
    print(f"5! = {factorial}")

TABLA DE TRACEO (OPCIÓN A: de menor a mayor):
==============================================
Vuelta | numero | factorial antes | factorial *= numero | factorial después
-------|--------|-----------------|---------------------|------------------
  1    |   1    |        1        |       1 x 1         |         1
  2    |   2    |        1        |       1 x 2         |         2
  3    |   3    |        2        |       2 x 3         |         6
  4    |   4    |        6        |       6 x 4         |        24
  5    |   5    |       24        |      24 x 5         |       120

RESULTADO FINAL: 5! = 120

TABLA DE TRACEO (OPCIÓN B: de mayor a menor):
==============================================
Vuelta | numero | factorial antes | factorial *= numero | factorial después
-------|--------|-----------------|---------------------|------------------
  1    |   5    |      5          |       5 x 1         |      5
  2    |   4    |      5          |       5 x 4         |     20
  3    |   3    |     20          |      20 x 3         |     60
  4    |   2    |     60          |      60 x 2         |    120
  5    |   1    |    120          |     120 x 1         |    120

RESULTADO FINAL: 5! = 120

================================================================================
CONCLUSIÓN: ¿Da lo mismo hacer de menor a mayor que de mayor a menor? SI
================================================================================
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

factorial = 1 #* TENER CUIDADO ACA NUNCA PONER factorial = 5 siempre comienza de 1 y nunca de 0
for numero in range(1,6):
    factorial *=numero
print(f"5! = {factorial}") #!afuera del bucle
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
factorial = 1 #* TENER CUIDADO ACA NUNCA PONER factorial = 5 siempre comienza de 1 y nunca de 0
for numero in range(1,6):
    factorial *=numero
    print(f"5! = {factorial}")#!adentro del bucle
#--------------------------------------------
print("-" * 50)
#--------------------------------------------