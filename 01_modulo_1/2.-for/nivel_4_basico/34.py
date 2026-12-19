# ============================================================
#  EJERCICIO 34 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Imprimir números del 1 al 100, pero detenerse al encontrar 
# el primer múltiplo de 7 mayor a 50.
# ============================================================

for i in range(1, 101):
    print(i)                          # 1. Imprime CUALQUIER número
    if (i % 7 == 0) and (i > 50):     # 2. ¿Es múltiplo de 7 Y mayor a 50?
        print(f"→ Encontré el primero: {i}. Me detengo.")
        break                         # 3. ¡STOP! Rompe el bucle