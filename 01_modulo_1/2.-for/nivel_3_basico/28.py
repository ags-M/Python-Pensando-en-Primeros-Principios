# ============================================================
#  EJERCICIO 29 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟠 BUCLES ANIDADOS Y PATRONES
# ============================================================
# ENUNCIADO:
# Dada una lista de listas (matriz 3x3), imprimir todos sus elementos.
# ============================================================
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for fila in matriz:          # recorre cada lista interna (cada fila)
    for elemento in fila:    # recorre cada número dentro de esa fila
        print(elemento)      # imprime uno por uno
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#? Variante: imprimir cada fila en una línea

for fila in matriz:
    for elemento in fila:
        print(elemento, end=" ")   # end=" " evita el salto de línea
    print()                        # salto de línea al terminar cada fila    

#--------------------------------------------
print("-" * 50)
#--------------------------------------------  