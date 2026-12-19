# 📝 consigna conta del 1 al 50 pero debe parar en el numero que es divisible por 7


i = 1
n = 50
while i <= n:
    print(i)
    
    i += 1

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
i = 1                          # 🚀 Arrancamos en 1
while i <= 50:                 # 🔁 Bucle hasta 50 (techo de seguridad)
    print(i)                   # 📢 Primero MOSTRAMOS el número
    if i % 7 == 0:             # 🔍 ¿Es divisible por 7? (resto = 0)
        break                  # 🛑 Si sí, CORTAMOS el bucle
    i += 1                     # ➕ Si no, avanzamos al siguiente

"""
Explicación

print(i) va primero: así mostrás cada número antes de evaluar si hay que cortar.

if i % 7 == 0: break: cuando encuentra un múltiplo de 7, sale del while inmediatamente.

i += 1 al final: se incrementa siempre (no solo cuando es par)
"""

"""
============================================================
TRACEO DEL EJERCICIO 40 - Versión correcta
============================================================

Vuelta | i al entrar | print(i) | ¿i % 7 == 0?         | Acción   | i al salir
-------|-------------|----------|----------------------|----------|-----------
  1    |      1      |    1     | 1 % 7 = 1 → No       | i += 1   |     2
  2    |      2      |    2     | 2 % 7 = 2 → No       | i += 1   |     3
  3    |      3      |    3     | 3 % 7 = 3 → No       | i += 1   |     4
  4    |      4      |    4     | 4 % 7 = 4 → No       | i += 1   |     5
  5    |      5      |    5     | 5 % 7 = 5 → No       | i += 1   |     6
  6    |      6      |    6     | 6 % 7 = 6 → No       | i += 1   |     7
  7    |      7      |    7 ✅  | 7 % 7 = 0 → SÍ       | break 🛑 |   sale

Salida en pantalla: 1 2 3 4 5 6 7
============================================================
"""

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

### Variante: si querés que NO imprima el múltiplo de 7 (que pare antes)

i = 1
while i <= 50:
    print(i)        # 📢 Primero muestra
    i += 1          # ➕ Después incrementa
    if i % 7 == 0:  # 🔍 Verifica el NUEVO valor
        break       # 🛑 Corta

#--------------------------------------------
print("-" * 50)
#--------------------------------------------