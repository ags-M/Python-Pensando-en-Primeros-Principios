# ============================================================
#  EJERCICIO 04 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Imprimir los múltiplos de 5 desde 5 hasta 50.
# ============================================================

# Tu código va aquí:

for n_mult_5 in range(5, 51):
    if n_mult_5 % 5 == 0:
     print(n_mult_5)
"""
El bucle for toma la variable i= n_mult_5 en el rango de 5 al 51, escribimos 51 por que simpre 
cuenta desde 0 y entonces el valor es de n - 1, siendo 51 asi llega al 50. 
Se pratica el modulo o resto de 5 igual a cero, es decir los numeros multiplos del 5 que son 
los que se imprimen, por ello print(n_mult_5).

"""