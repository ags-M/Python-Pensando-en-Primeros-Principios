# ============================================================
#  EJERCICIO 30 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟠 BUCLES ANIDADOS Y PATRONES
# ============================================================
# ENUNCIADO:
# Generar todas las combinaciones de 3 letras usando "a", "b" y "c".
# ============================================================

letras = ["a", "b", "c"]

"""
a bucle externo for es recorrido por el bucle interno for iterando 3 veces da las combinaciones bc cb aa
b bucle externo for es recorrido por el bucle interno for iterando 3 veces da las combinaciones ba bc bb
c bucle externo for es recorrido por el bucle interno for iterando 3 veces da las combinaciones ca cb cc

combinaciones 3 x 3 = 9

""" 
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

contador = 0
for letra1 in (letras):
    for letra2 in (letras):
        contador += 1
        print(f"Combinaciones {letra1} {letra2}")
#--------------------------------------------
print("-" * 50)
#--------------------------------------------       

print(f"Existen: {contador} combinaciones")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

