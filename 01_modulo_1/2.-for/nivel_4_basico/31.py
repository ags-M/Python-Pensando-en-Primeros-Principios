# ============================================================
#  EJERCICIO 31 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Imprimir números del 1 al 20, pero saltar los múltiplos de 3 (usar continue).
# ============================================================

# Tu código va aquí:
"""
┌─────────────────────────────────────────────┐
│ PROBLEMA: Imprimir 1 al 20                  │
│         Saltar múltiplos de 3               │
├─────────────────────────────────────────────┤
│ Recorrer números 1 a 20                     │
│ Si es múltiplo de 3 → saltar (continue)     │
│ Si no → imprimir                            │
│                                             │
│ Múltiplos de 3 a saltar:                    │
│ 3, 6, 9, 12, 15, 18                         │
└─────────────────────────────────────────────┘

"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# Imprimir números del 1 al 20, pero saltar los múltiplos de 3
contador = 0
for i in range(1, 21):
    if i % 3 == 0:
        continue #* Salta los múltiplos de 3
    print(i, end=" - ")     #! Imprime con espacio - espacio (no salto de línea)
print() #? este imprime un salto de linea

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
"""
┌──────────────────────────────────────────────────────┐
│ PROBLEMA: Contar cuántos múltiplos de 3 se saltaron  │
├──────────────────────────────────────────────────────┤
│ Necesito:                                            │
│ 1. Un contador (empieza en 0)                        │
│ 2. Cada vez que i % 3 == 0 → sumar 1 al contador    │
│ 3. Al final, imprimir el contador                    │
└──────────────────────────────────────────────────────┘

"""
# Imprimir números del 1 al 20, pero saltar los múltiplos de 3
contador_multiplos3 = 0                    # ← Contador FUERA del bucle

for i in range(1, 21):
    if i % 3 == 0:
        contador_multiplos3 += 1           # ← Suma 1 CADA vez que salta
        continue                          # Salta el múltiplo de 3
    print(i, end=" - ")

print()                                   # Salto de línea al final
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
print(f"Se saltaron {contador_multiplos3} múltiplos de 3")
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# Imprimir números del 1 al 20, saltar múltiplos de 3
# y mostrar cuáles fueron saltados
"""
┌──────────────────────────────────────────────────────┐
│ PROBLEMA: Mostrar cuáles fueron los múltiplos        │
│         de 3 que se saltaron                         │
├──────────────────────────────────────────────────────┤
│ Necesito:                                            │
│ 1. Una lista vacía ANTES del bucle                   │
│ 2. Cada vez que salto un múltiplo → agregarlo        │
│    a la lista con append()                           │
│ 3. Al final, imprimir la lista                       │
└──────────────────────────────────────────────────────┘
"""
contador_multiplos3 = 0
multiplos_saltados3 = []              # ← Lista vacía (FUERA del bucle)

for i in range(1, 21):
    if i % 3 == 0:
        contador_multiplos3 += 1
        multiplos_saltados3.append(i) # ← Agrega el número a la lista
        continue
    print(i, end=" - ")

print()
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
print(f"Se saltaron {contador_multiplos3} múltiplos de 3")
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
print(f"Los múltiplos saltados fueron: {multiplos_saltados3}")
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
"""
REGLA CLAVE
┌──────────────────────────────────────────────────────────────┐
│ LISTAS PARA ACUMULAR VALORES:                                │
│                                                              │
│ Declaración (lista = [])    → FUERA del bucle                │
│ Agregar (lista.append(x))   → DENTRO de la condición         │
│ Impresión final             → FUERA del bucle (al final)     │
│                                                              │
│ Si declarás la lista DENTRO del bucle,                       │
│ se resetea a [] en cada vuelta → siempre marca 1 elemento    │
└──────────────────────────────────────────────────────────────┘

"""