# ============================================================
#  EJERCICIO 39 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Dada una lista de números, separarlos en dos listas: pares e impares.
# ============================================================

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

n_pares = [] 
n_impares = []

for n in numeros:
    if n % 2 == 0:
        n_pares.append(n)
    else:                          # ✅ Si no es par, ES impar
        n_impares.append(n)

print("Pares:", n_pares)       # [2, 4, 6, 8, 10]
print("Impares:", n_impares)   # [1, 3, 5, 7, 9]

