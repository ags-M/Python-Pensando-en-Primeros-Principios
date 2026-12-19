# ============================================================
#  EJERCICIO 38 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Imprimir los números del 1 al 30, reemplazando:
# - múltiplos de 3 por "fizz"
# - múltiplos de 5 por "buzz"
# - múltiplos de ambos por "fizzbuzz"
# ============================================================

for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:   # 1°: múltiplo de AMBOS (15)
        print("fizzbuzz")
    elif i % 3 == 0:                 # 2°: múltiplo de 3
        print("fizz")
    elif i % 5 == 0:                 # 3°: múltiplo de 5
        print("buzz")
    else:                            # 4°: ningún múltiplo
        print(i)