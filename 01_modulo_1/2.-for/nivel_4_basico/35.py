# ============================================================
#  EJERCICIO 35 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Dada una lista, eliminar los elementos duplicados usando un for y una nueva lista.
# ============================================================

numeros = [1, 2, 3, 2, 5, 1, 6, 3, 7, 5]
numeros_sinDuplicados = [ ]
for n in numeros:
    if n not in numeros_sinDuplicados: #? NO todo n ingresa en la lista numeros_sinDuplicados
        numeros_sinDuplicados.append(n) #* se agregan los n que no son duplicados
print(numeros_sinDuplicados) #! fuera del bucle for para que no itere

"""
🔴 Traceo de la Iteracion:  

[1]
[1, 2]
[1, 2, 3]
[1, 2, 3]
[1, 2, 3, 5]
[1, 2, 3, 5]
[1, 2, 3, 5, 6]
[1, 2, 3, 5, 6]
[1, 2, 3, 5, 6, 7]
[1, 2, 3, 5, 6, 7] 10 iteraciones y va sacando los numeros duplicados

"""
