# ============================================================
#  EJERCICIO 06 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟢 FUNDAMENTOS BÁSICOS
# ============================================================
# ENUNCIADO:
# Calcular la suma de los números del 1 al 5.
# ============================================================

# Tu código va aquí:

"""
🧩 Para realizar el ejercicio se ven las 3 piezas que se necesitan:

"""
#* 1.- un acumulador----> variable que guarda la suma parcial ---> suma =0
#* 2.- Bucle for 
#* 3.- la variable suma interna que funciona en cada ciclo del bucle for ---> suma += numero

"""
-------------------------------------------------------------------------------------------
A tener en cuenta range(inicio, fin, paso) NO incluye el fin, por que cuenta desde cero y entonces hace n - 1
de alli que se le suma al rango fin uno
-------------------------------------------------------------------------------------------
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

suma = 0
for numero in range(1, 6):
    suma += numero #!← solo esto adentro del bucle for
    print(f"Número: {numero}Suma acumulada: {suma}") #* CON SANGRIA asi esta dentro del bucle for

#--------------------------------------------
print("-" * 50)
#--------------------------------------------


suma = 0
for numero in range(1, 6):
    suma += numero #!← solo esto adentro del bucle for
print(f"Suma total: {suma}") #* SIN SANGRIA asi esta fuera del bucle for

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

"""

================================================================================
ACUMULADOR: ¿print DENTRO o FUERA del for?
Ejemplo con números del 1 al 5
================================================================================

VERSIÓN A: print DENTRO del for (muestra cada paso)
---------------------------------------------------
    suma = 0
    for numero in range(1, 6):
        suma += numero
        print(f"Número: {numero} → Suma acumulada: {suma}")   # ← con sangría

SALIDA A:
    Número: 1 → Suma acumulada: 1
    Número: 2 → Suma acumulada: 3
    Número: 3 → Suma acumulada: 6
    Número: 4 → Suma acumulada: 10
    Número: 5 → Suma acumulada: 15


VERSIÓN B: print FUERA del for (muestra solo el total)
------------------------------------------------------
    suma = 0
    for numero in range(1, 6):
        suma += numero                                       # ← solo esto adentro
    print(f"Suma total: {suma}")                             # ← SIN sangría

SALIDA B:
    Suma total: 15

================================================================================
TRACEO DE LA VERSIÓN B (el acumulador igual trabaja en cada vuelta)
================================================================================
Vuelta | numero | suma antes | suma += numero | suma después | ¿imprime?
-------|--------|------------|----------------|--------------|-----------
  1    |   1    |     0      |     0 + 1      |      1       | No
  2    |   2    |     1      |     1 + 2      |      3       | No
  3    |   3    |     3      |     3 + 3      |      6       | No
  4    |   4    |     6      |     6 + 4      |     10       | No
  5    |   5    |    10      |    10 + 5      |     15       | No
  fin  |   —    |     —      |  sale del for  |     15       | SÍ → "Suma total: 15"

CLAVE: el acumulador suma en TODAS las vueltas igual.
       Lo único que cambia es CUÁNDO mostrás el resultado.
================================================================================
"""
"""
================================================================================
COMPARACIÓN: range(1, 101) vs range(101)
¿Cambia el resultado de la suma?
================================================================================

VERSIÓN A: range(1, 101) → del 1 al 100
--------------------------------------------------
    suma = 0
    for numero in range(1, 101):
        suma += numero
    print(f"Suma: {suma}")

TRACEO (abreviado, solo las primeras y últimas vueltas):
Vuelta | numero | suma antes | suma después
-------|--------|------------|-------------
  1    |   1    |     0      |      1
  2    |   2    |     1      |      3
  3    |   3    |     3      |      6
 ...   |  ...   |    ...     |     ...
 100   |  100   |   4950     |    5050

RESULTADO A: 5050 ✅


VERSIÓN B: range(101) → del 0 al 100
--------------------------------------------------
    suma = 0
    for numero in range(101):
        suma += numero
    print(f"Suma: {suma}")

TRACEO (abreviado):
Vuelta | numero | suma antes | suma después
-------|--------|------------|-------------
  1    |   0    |     0      |      0   ← ¡el 0 no suma nada!
  2    |   1    |     0      |      1
  3    |   2    |     1      |      3
  4    |   3    |     3      |      6
 ...   |  ...   |    ...     |     ...
 101   |  100   |   4950     |    5050

RESULTADO B: 5050 ✅ (¡IGUAL!)

================================================================================
CONCLUSIÓN:
- Numéricamente: AMBOS dan 5050 (el 0 no afecta la suma)
- Conceptualmente: SON DISTINTOS
    * range(1, 101) → cumple el enunciado "del 1 al 100" ✅
    * range(101)    → NO cumple el enunciado (incluye el 0) ❌

REGLA: cuando el enunciado dice "del 1 al N", usá range(1, N+1).
       el 0 puede no cambiar el resultado de una suma, pero sí de otros cálculos.

💡 ¿Cuándo SÍ cambiaría el resultado?

👉 Lección: el 0 no afecta a la suma, pero sí afecta al conteo, al producto (multiplicar por 0 da 0), 
y a muchas otras operaciones. Veamos un ejemplo:

================================================================================
"""
#*sumando
# Con range(1, 101): cuenta 100 números
contador = 0
for numero in range(1, 101):
    contador += 1
print(contador)   #! → 100 resultado final

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
#*sumando
# Con range(101): cuenta 101 números (incluye el 0)
contador = 0
for numero in range(101):
    contador += 1
print(contador)   #! → 101 ❌ resultado final diferente

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

#*multiplicando 
producto = 1  #! ← ¡Importante! Arrancamos en 1, no en 0

for numero in range(1, 6):  # Del 1 al 5
    producto *= numero      #? Equivalente a: producto = producto * numero
print(f"El producto es: {producto}")

"""
================================================================================
TRACEO: Acumulador de MULTIPLICACIÓN (del 1 al 5)
================================================================================

CÓDIGO:
    producto = 1
    for numero in range(1, 6):
        producto *= numero
    print(f"El producto es: {producto}")

TABLA DE TRACEO:
================
Vuelta | numero | producto antes | producto *= numero | producto después
-------|--------|----------------|--------------------|------------------
  1    |   1    |       1        |      1 * 1         |        1
  2    |   2    |       1        |      1 * 2         |        2
  3    |   3    |       2        |      2 * 3         |        6
  4    |   4    |       6        |      6 * 4         |       24
  5    |   5    |      24        |     24 * 5         |      120

SALIDA EN PANTALLA:
    El producto es: 120

✅ EXPLICACIÓN: 
   - Si hubiéramos iniciado en 0, la primera vuelta habría sido 0 * 1 = 0, 
     y todas las siguientes habrían sido 0.
   - Por eso, para multiplicar, SIEMPRE arrancamos en 1.
================================================================================
"""