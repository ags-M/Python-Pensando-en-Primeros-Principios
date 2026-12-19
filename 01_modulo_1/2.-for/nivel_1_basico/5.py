# ============================================================
#  EJERCICIO 05 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Contar hacia atrás desde 10 hasta 1 (cuenta regresiva).
# ============================================================

# Tu código va aquí:

for i in range(10, 0, -1):# range(inicio, fin, paso)
    print(i)
"""
Parámetro                Valor                 Significado

inicio                    10                  Arranca en 10
fin                        0             Para antes de llegar a 0 (o sea, llega hasta 1)
paso                      -1              Baja de a 1 (cuenta regresiva)

Siempre hay que tener en cuenta que se cuenta desde 0 y como es 0 , 1, .....9 hay 10 digitos, 
al escribir de modo regresivo desde 10 si el valor final ponemos 1 cortaria en 2 e imprime 2
por eso ponemos 0 para que el bucle corte en 1 
"""