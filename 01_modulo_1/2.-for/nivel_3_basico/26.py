# ============================================================
#  EJERCICIO 26 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟠 BUCLES ANIDADOS Y PATRONES
# ============================================================
# ENUNCIADO:
# Imprimir un cuadrado de asteriscos de NxN (pedir N al usuario).
# ============================================================

n_cuadrado = int(input("ingresa un numero entero: "))

for i in range(n_cuadrado): #! bucle externo
    lado = ""
    for j in range(n_cuadrado): #! bucle interno
        lado += " * "
    print(lado)