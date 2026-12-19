# ============================================================
#  EJERCICIO 23 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟠 BUCLES ANIDADOS Y PATRONES
# ============================================================
# ENUNCIADO:
# Imprimir un triángulo centrado (pirámide) de 5 filas.
# Salida esperada:
#     *
#    ***
#   *****
#  *******
# *********
# ============================================================
#--------------------------------------------
print("-" * 50)
#-------------------------------------------- 
"""
🧠 Analogía clínica: Bucle anidado:

Imagina que tenés 5 turnos (filas) y en cada turno revisás pacientes (columnas).

Bucle externo (for fila): recorre los turnos del día.
Bucle interno (for columna): en CADA turno, hacés una ronda completa revisas a los pacientes.

La clave: la cantidad de pacientes que revisás CAMBIA según el turno. No revisás siempre la misma cantidad. 
Por eso el range interno debe depender de la fila actual.

🧩 Las 4 fases aplicadas al ejercicio de la piramide

1.-Fase 1: Descomposición

Para cada fila f (de 1 a 5), necesito:
Calcular cuántos espacios imprimir.
Calcular cuántos asteriscos imprimir.
Imprimir la concatenación.

2.-Fase 2: Reconocimiento de Patrones:

+--------+----------+------------+------------------+------------------+
| Fila f | Espacios | Asteriscos | Fórmula espacios | Fórmula asteris. |
+--------+----------+------------+------------------+------------------+
|   1    |    4     |     1      |  5 - f = 4       |  2*f - 1 = 1     |
|   2    |    3     |     3      |  5 - f = 3       |  2*f - 1 = 3     |
|   3    |    2     |     5      |  5 - f = 2       |  2*f - 1 = 5     |
|   4    |    1     |     7      |  5 - f = 1       |  2*f - 1 = 7     |
|   5    |    0     |     9      |  5 - f = 0       |  2*f - 1 = 9     |
+--------+----------+------------+------------------+------------------+

3.-Fase 3: Abstracción:

Las fórmulas mágicas:
espacios = 5 - f
asteriscos = 2 * f - 1 (ejemplo por cada fila se cuenta que 2 x 1 - 1 = una *)

4.-Fase 4: Algoritmo (pseudocódigo):

para f desde 1 hasta 5:
    espacios = " " repetido (5 - f) veces
    asteriscos = "*" repetido (2*f - 1) veces
    imprimir espacios + asteriscos
_______________________________________________________________________________
🧠 ¿Qué es un bucle anidado? (Explicación técnica)
Un bucle anidado es un for (o while) que está dentro del cuerpo de otro for
(ejemplo un reloj marca las horas -bucle externo- y los minutos -bucle interno)

for variable_externa in secuencia_externa:
    # Este bloque se ejecuta N veces
    for variable_interna in secuencia_interna:
        # Este bloque se ejecuta M veces POR CADA vuelta del externo
        print(variable_externa, variable_interna)

"""
filas = 5

for f in range(1, filas + 1):
    # Bucle interno 1: imprimir espacios
    for _ in range(filas - f):
        print(" ", end="")
    
    # Bucle interno 2: imprimir asteriscos
    for _ in range(2 * f - 1):
        print("*", end="")
    
    # Salto de línea al terminar cada fila
    print()

#--------------------------------------------
print("-" * 50)
#-------------------------------------------- 

#!Código resuelto de manera simple y con una solución mas limpia

filas = 5
for f in range(1, filas + 1):
    espacios = " " * (filas - f)
    asteriscos = "*" * (2 * f - 1)
    print(espacios + asteriscos)

"""
+---------------------------+-------------------------------------------------------+
| FASE                      | APLICACIÓN TÉCNICA                                    |
+---------------------------+-------------------------------------------------------+
| 1. Descomposición         | Para cada fila f (1 a 5):                             |
|                           |   a) Calcular espacios = 5 - f                        |
|                           |   b) Calcular asteriscos = 2*f - 1                    |
|                           |   c) Imprimir concatenación por que son strings       |
+---------------------------+-------------------------------------------------------+
| 2. Patrones               | Multiplicación de strings: " " * n repite n veces.    |
|                           | "*" * m repite m veces. No necesitamos otro for.      |
+---------------------------+-------------------------------------------------------+
| 3. Abstracción            | Solo importan dos variables por fila: espacios y      |
|                           | asteriscos. El resto (colores, contenido) es ruido.   |
+---------------------------+-------------------------------------------------------+
| 4. Algoritmo              | for f in range(1, 6):                                 |
|                           |     espacios = " " * (5 - f)                          |
|                           |     asteriscos = "*" * (2*f - 1)                      |
|                           |     print(espacios + asteriscos)                      |
+---------------------------+-------------------------------------------------------+
"""
#--------------------------------------------
print("-" * 50)
#-------------------------------------------- 
