# ============================================================
#  EJERCICIO 09 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Pedir al usuario un número y mostrar su tabla de multiplicar del 1 al 10.
# ============================================================
numero = int(input("ingresa un numero entero del 1 al 10: "))
for i in range(1, 11):
    print(f"tabla del {numero} X {i} = {numero * i}")
