# ============================================================
#  EJERCICIO 25 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟠 BUCLES ANIDADOS Y PATRONES
# ============================================================
# ENUNCIADO:
# Imprimir todas las combinaciones posibles de dos dados (1-6).
# ============================================================
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
#! Tengo dos dados cada uno tiene 6 caras. 
#! Por lo que puedo usar dos bucles for anidados para recorrer 
#! todas las combinaciones posibles de los valores de los dados. 

 
#* 1. DESCOMPOSICIÓN (dividir el problema)
"""
┌─────────────────────────────────────────────┐
│ PROBLEMA: Combinaciones de 2 dados          │
├─────────────────────────────────────────────┤
│ Dado 1: valores 1, 2, 3, 4, 5, 6            │
│ Dado 2: valores 1, 2, 3, 4, 5, 6            │
│                                             │
│ Para CADA valor del dado 1                  │
│   → recorrer TODOS los valores del dado 2   │
│   → imprimir el par                         │
│                                             │
│ Total combinaciones: 6 X 6 = 36             │
└─────────────────────────────────────────────┘

"""
#* 2. RECONOCIMIENTO DE PATRONES (qué se repite)
"""
┌─────────────────────────────────────────────┐
│ PATRÓN: Bucle FOR anidado                   │
├─────────────────────────────────────────────┤
│ for variable1 in rango:     ← EXTERNO       │
│     for variable2 in rango: ← INTERNO       │
│         acción con var1 y var2              │
│                                             │
│ El interno se ejecuta COMPLETO              │
│ por CADA vuelta del externo                 │
└─────────────────────────────────────────────┘

"""
#* 3. ABSTRACCIÓN (lo esencial)
#? Solo necesitás imprimir los valores de dado1 y dado2. 

#* 4. DISEÑO del Algoritmo
#? Imprimir todas las combinaciones posibles de dos dados (1-6)

for dado1 in range(1, 7):              # Bucle externo: dado1 va de 1 a 6
    for dado2 in range(1, 7):          # Bucle interno: dado2 va de 1 a 6
        print(f"Dado1: {dado1}, Dado2: {dado2}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#! EL MISMO EJERCICIO PERO queremos saber cuantas vueltas realiza el dado2 con respecto al dado1

contador = 0                          # Variable para contar

for dado1 in range(1, 7):             # EXTERNO: 6 vueltas (1,2,3,4,5,6)
    for dado2 in range(1, 7):         # INTERNO: 6 vueltas CADA VEZ
        contador += 1                 # Suma 1 en cada vuelta interna
        print(f"Vuelta {contador}: Dado1={dado1}, Dado2={dado2}")

print(f"\nTotal de vueltas: {contador}")

"""
TRACEO
┌──────────────────────────────────────────────────────┐
│ dado1=1 → dado2 recorre 1,2,3,4,5,6  → 6 vueltas     │
│ dado1=2 → dado2 recorre 1,2,3,4,5,6  → 6 vueltas     │
│ dado1=3 → dado2 recorre 1,2,3,4,5,6  → 6 vueltas     │
│ dado1=4 → dado2 recorre 1,2,3,4,5,6  → 6 vueltas     │
│ dado1=5 → dado2 recorre 1,2,3,4,5,6  → 6 vueltas     │
│ dado1=6 → dado2 recorre 1,2,3,4,5,6  → 6 vueltas     │
├──────────────────────────────────────────────────────┤
│ TOTAL: 6 + 6 + 6 + 6 + 6 + 6 = 36 vueltas            │
│ O más rápido: 6 X 6 = 36                             │
└──────────────────────────────────────────────────────┘
regla clave
┌──────────────────────────────────────────────────────┐
│ Bucles anidados = MULTIPLICACIÓN                     │
│                                                      │
│ Externo: N vueltas                                   │
│ Interno: M vueltas POR CADA vuelta del externo       │
│ Total: N X M                                         │
└──────────────────────────────────────────────────────┘

"""

#--------------------------------------------
print("-" * 50)
#--------------------------------------------