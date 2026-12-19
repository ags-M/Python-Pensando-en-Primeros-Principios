# ============================================================
#  EJERCICIO 17 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Contar cuántas veces aparece la letra "a" en una frase ingresada por el usuario.
# ============================================================


# descomposicion de cada caracter o letra de una frase debo tomar la letra a

# registro de patrones como es un bucle for debe recorrer la palabra y tomar la letra a
# siempre que la letra sea igual a "a", un contador se incrementara en cada iteraccion

# abstraccion solo tomo la letra a "comparar cada elemento con un valor objetivo". 
# Eso es exactamente lo que hace el if letra == "a".

# diseño de algoritmos ✅ El orden es lógico: inicializar → recorrer → contar → imprimir
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
palabra = input("Ingresa una palabra: ")   # 1. Entrada: pedimos la frase (str)
contador = 0                                # 2. Inicialización: el acumulador arranca en 0
for letra in palabra:                       # 3. Recorrido: el for toma cada carácter de la cadena
    if letra.lower() == "a":                # 4. Condición: ¿este carácter es "a"?
        contador += 1                       # 5. Acumulación: si sí, sumamos 1
print(f"la cantidad de veces que aparece la a es de: {contador}")  # 6. print fuera del bucle

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# 🎯 Desafío extra

#! Contar cuántas palabras tiene la frase (usando palabra.split()).

# descomposicion de la frase debo tomar cada palabra. 
# ✅ Correcto, pero el for no te da palabras por sí solo. 
# Primero tenés que convertir la frase en lista con split().

#⚠️ Registro de patrones:
#  El for recorre lo que le des. Si le das una str, recorre caracteres. 
# Si le das una list, recorre elementos. 
# Ese es el patrón clave: for x in lista → elementos; for x in str → caracteres.

# abstraccion solo tomo cada palabra de la frase. 

# diseño de algoritmos 
# ✅ El orden es lógico: 1ro- Transformar con split para que no cuente espacios
# inicializar → recorrer → contar → imprimir la cantidad de palabras en la frase

frase = "Hoy estoy estudiando Python  y ademas llevando el Plan para el nuevo Desarrollador 2027"
palabras = frase.split()   # 1. split() separa por espacios → lista de palabras
contador = 0               # 2. Inicializo contador
for palabra in palabras:   # 3. Recorro la LISTA de palabras (no la frase)
    contador += 1          # 4. Cada elemento es una palabra → sumo 1
print(f"La cantidad de palabras en la frase es de: {contador}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# modo simple:

frase = "Hoy estoy estudiando Python  y ademas llevando el Plan para el nuevo Desarrollador 2027"
palabras = frase.split()
print(f"La cantidad de palabras es: {len(palabras)}")

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

"""
⚠️ Trampas comunes en este ejercicio

| Lo que recorre el `for`        | Tipo   | Qué te da en cada iteración              |
|--------------------------------|--------|--------------------------------------    |
| `for x in "hola"`              | `str`  | `'h'`, `'o'`, `'l'`, `'a'` (caracteres)  |
| `for x in ["hola", "mundo"]`   | `list` | `'hola'`, `'mundo'` (palabras)           |
| `for x in "hola mundo".split()`| `list` | `'hola'`, `'mundo'` (palabras)           |

📝 Regla de oro: 
si el for solo sirve para contar, probablemente len() lo reemplaza. 
Si el for hace algo más (filtrar, transformar, acumular con lógica), entonces el for es 
la herramienta correcta.

"""