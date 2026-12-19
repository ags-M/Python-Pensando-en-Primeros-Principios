# ============================================================
#  EJERCICIO 28 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟠 BUCLES ANIDADOS Y PATRONES
# ============================================================
# ENUNCIADO:
# Imprimir los números primos del 1 al 50.
# ============================================================
#! lLa definición de primo, bien leída:
#! Un número es primo si sus UNICOS divisores son 1 y él mismo 
#!(ojo todos los numero son divisible por si mismo y por uno, SEGUIR LEYENDO)
#! Fijate la palabra "únicos". No dice "no se puede dividir por sí mismo". 
#! Dice que no hay otros además de 1 y él mismo, VER 🟢 .

for i in range(2, 51):
    if all(i % j != 0 for j in range(2, i)): #? este for funciona como generador va de 2 a i-1
        print(i)
 
#* all es una función incorporada (built-in), recibe del generador for j → es la función que recibe 
#* un iterable y devuelve True/False.
"""
🟢  ENTENDIENDO LA CONDICION if all(i % j != 0

para ser entendido el generador for j in range(2, i) supongamos que i es 7, pero por ser
un generador for con j le ofrece a all(i % j != 0) esto:

j = 2  →  7 % 2 = 1  →  resto ≠ 0  →  True   (2 no divide a 7)
j = 3  →  7 % 3 = 1  →  resto ≠ 0  →  True   (3 no divide a 7)
j = 4  →  7 % 4 = 3  →  resto ≠ 0  →  True   (4 no divide a 7)
j = 5  →  7 % 5 = 2  →  resto ≠ 0  →  True   (5 no divide a 7)
j = 6  →  7 % 6 = 1  →  resto ≠ 0  →  True   (6 no divide a 7) RECORDAR i -1
🎯 EN CONSECUENCIA EL RESTO ES DIFERENTE DE CERO!!! ES TRUE # ENTONCES ES UN NUMERO PRIMO

OTRO EJEMPLO i = 5
5 % 2 que es 2? es j ahora tiene resto cero? NO
5 % 3 que es 3? es j ahora tiene resto cero? NO
5 % 4 que es 4? es j ahora tiene resto cero? NO RECORDAR i -1
EN CONSECUENCIA EL RESTO ES DIFERENTE DE CERO!!! ES TRUE # ENTONCES ES UN NUMERO PRIMO

OTRO EJEMPLO i = 6
6 % 2 que es 2? es j ahora tiene resto cero? SI
EN CONSECUENCIA EL RESTO ES IGUAL A CERO!!! ES FALSE # ENTONCES NO ES UN NUMERO PRIMO

🎯 FRASE final:

"El for i externo fija un i. Para ese i, el generador for j in range(2, i) produce j = 2, 3, ..., i-1. 
all() revisa todos esos j y pregunta si el resto i % j es distinto de 0. Si todos son distintos de 0 
(ningún j dividió a i), all() devuelve True, el if se cumple y se imprime i como primo. 
Parece dado vuelta porque hay doble negación: 'ningún j divide' se escribe 'todos los j 
no dividen' = all(... != 0)."

"""