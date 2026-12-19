# ============================================================
#  EJERCICIO 08 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Imprimir la tabla de multiplicar del 7 (7x1, 7x2, ... 7x10).
# ============================================================
"""
================================================================================
TRACEO: Tabla de multiplicar del 7
EJERCICIO 08 - BUCLE FOR
================================================================================

CÓDIGO:
    for i in range(1, 11):
        print(f"tabla: 7 X {i} = {7 * i}")

TABLA DE TRACEO:
================
Vuelta |   i   |  7 * i  | Muestra en pantalla
-------|-------|---------|---------------------
  1    |   1   |    7    | tabla: 7 X 1 = 7
  2    |   2   |   14    | tabla: 7 X 2 = 14
  3    |   3   |   21    | tabla: 7 X 3 = 21
  4    |   4   |   28    | tabla: 7 X 4 = 28
  5    |   5   |   35    | tabla: 7 X 5 = 35
  6    |   6   |   42    | tabla: 7 X 6 = 42
  7    |   7   |   49    | tabla: 7 X 7 = 49
  8    |   8   |   56    | tabla: 7 X 8 = 56
  9    |   9   |   63    | tabla: 7 X 9 = 63
 10    |  10   |   70    | tabla: 7 X 10 = 70

SALIDA EN PANTALLA:
tabla: 7 X 1 = 7
tabla: 7 X 2 = 14
tabla: 7 X 3 = 21
tabla: 7 X 4 = 28
tabla: 7 X 5 = 35
tabla: 7 X 6 = 42
tabla: 7 X 7 = 49
tabla: 7 X 8 = 56
tabla: 7 X 9 = 63
tabla: 7 X 10 = 70


ANÁLISIS:
- Son 10 líneas (una por cada multiplicador del 1 al 10)
- En cada línea aparecen 3 cosas:
    1. El número fijo: 7
    2. El multiplicador: 1, 2, 3, ... 10 (este es el que VARÍA)
    3. El resultado: 7 × multiplicador
- se necesita UN bucle for que recorra los multiplicadores del 1 al 10
================================================================================
"""

#! esl multiplicador es " i "

for i in range(1,11):
    print(f"tabla: 7 X {i} = {7 * i}")

   