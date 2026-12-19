# ============================================================
#  EJERCICIO 01 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Imprimir números del 1 al 10 usando for y range().
# ============================================================

for i in range(1, 11):   # 11 porque el límite superior es exclusivo
    print(i)

"""
El bucle for por medio de la variable i recorre el rango de numeros desde 1 al 11 -1 = 10. n -1 por que
tiene en cuenta el inicio con 0 en su recorrido y si el rango final fuera 10 llegaria a escribir 9, 
por eso ponemos 11 para compensar ese detalle:
1                            1
2                            2
3                            3
4                            4
5                            5
6                            6
7                            7
8                            8
9                            9                              
9 con rango(1, 10)          10  con rango(1, 11)    
"""