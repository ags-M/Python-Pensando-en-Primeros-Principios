# ============================================================
#  EJERCICIO 40 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Pedir 10 números al usuario y mostrarlos ordenados de mayor a menor
# (sin usar sort(), construyendo la lista ordenada manualmente con for).
# ============================================================

# ============================================================
# PEDIR 10 NÚMEROS Y ORDENARLOS DE MAYOR A MENOR
# ============================================================

# --- PASO 1: Pedir los 10 números ---
numeros = []
for i in range(10):
    n = int(input(f"Ingresá el número: "))
    numeros.append(n)

print(f"\nLista original: {numeros}")

# --- PASO 2: Ordenar de MAYOR a MENOR ---
ordenada = []                        # lista vacía donde vamos a guardar los ordenados

for i in range(10):                  # repetimos 10 veces
    mayor = max(numeros)             # buscamos el más grande
    ordenada.append(mayor)           # lo agregamos a la lista ordenada
    numeros.remove(mayor)            # lo sacamos de la lista original el numero mayor por cada iteracion
    
print("Lista ordenada:", ordenada)
