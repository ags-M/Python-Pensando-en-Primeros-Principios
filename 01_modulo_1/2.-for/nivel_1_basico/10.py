# ============================================================
#  EJERCICIO 10 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Imprimir los primeros 10 cuadrados perfectos (1, 4, 9, 16...).
# ============================================================

"""

================================================================================
TRACEO: Primeros 10 cuadrados perfectos
EJERCICIO 10 - BUCLE FOR
================================================================================

CÓDIGO (versión de Alejandro):
    for i in range(1, 11):
        print(f"Los primeros numeros al cuadrado son: {i**2}")

TABLA DE TRACEO:
================
Vuelta |   i   |  i**2  | Muestra en pantalla
-------|-------|--------|----------------------------------------------
  1    |   1   |   1    | Los primeros numeros al cuadrado son: 1
  2    |   2   |   4    | Los primeros numeros al cuadrado son: 4
  3    |   3   |   9    | Los primeros numeros al cuadrado son: 9
  4    |   4   |  16    | Los primeros numeros al cuadrado son: 16
  5    |   5   |  25    | Los primeros numeros al cuadrado son: 25
  6    |   6   |  36    | Los primeros numeros al cuadrado son: 36
  7    |   7   |  49    | Los primeros numeros al cuadrado son: 49
  8    |   8   |  64    | Los primeros numeros al cuadrado son: 64
  9    |   9   |  81    | Los primeros numeros al cuadrado son: 81
 10    |  10   | 100    | Los primeros numeros al cuadrado son: 100

✅ LÓGICA CORRECTA: los cuadrados se calculan bien (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
⚠️ FORMATO MEJORABLE: el título se repite en cada línea

================================================================================

    for i in range(1, 11):
        print(f"{i}² = {i**2}")  Mensaje corto                       

SALIDA 

1² = 1
2² = 4
3² = 9
4² = 16
5² = 25
6² = 36
7² = 49
8² = 64
9² = 81
10² = 100

================================================================================
"""

for i in range(1, 11):
    print(f"{i}²: {i**2}") #! {i}² como se coloca el cuadrado, en Linux: 
                           #!Presioná Ctrl + Shift + u (aparecerá una u subrayada). 
                           #! Soltá las teclas, escribí 00b2 y presioná Enter.