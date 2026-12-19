# ============================================
# BLOQUE 1: INICIAL — EJERCICIOS 1 A 20
# ============================================

# --- EJERCICIO 1 ---
# Creá un string `saludo` con el valor "Hola mundo" e imprimilo.
saludo = "Hola mundo"
print(saludo)


# --- EJERCICIO 2 ---
# Imprimí la longitud del string anterior con len().
print(len(saludo))


# --- EJERCICIO 3 ---
# Dado `s = "python"` imprimí el primer y el último carácter usando índices.
s = "python"
print(s[0], s[-1])


# --- EJERCICIO 4 ---
# Dado `s = "programación"` imprimí el carácter del índice 5.
s = "programación"
print(s[5])


# --- EJERCICIO 5 ---
# Dado `s = "abcdefgh"` usá slicing para obtener "cde".
s = "abcdefgh"
print(s[2:5])


# --- EJERCICIO 6 ---
# Con la misma `s`, obtené los primeros 3 caracteres.
print(s[:3])


# --- EJERCICIO 7 ---
# Con la misma `s`, obtené desde el índice 4 hasta el final.
print(s[4:])


# --- EJERCICIO 8 ---
# Invertí el string "Hola" usando slicing.
s = "Hola"
print(s[::-1])


# --- EJERCICIO 9 ---
# Convertí "hola mundo" a mayúsculas y luego a minúsculas.
s = "hola mundo"
print(s.upper())
print(s.lower())


# --- EJERCICIO 10 ---
# Capitalizá el string "python es genial".
s = "python es genial"
print(s.capitalize())


# --- EJERCICIO 11 ---
# Aplicá title() al string "maría pérez gonzález".
s = "maría pérez gonzález"
print(s.title())


# --- EJERCICIO 12 ---
# Quitá los espacios al inicio y final de "   hola   ".
s = "   hola   "
print(s.strip())


# --- EJERCICIO 13 ---
# Concatená "Hola" y "Mundo" con un espacio en el medio. Imprimí el resultado.
s1 = "Hola"
s2 = "Mundo"
print(s1 + " " + s2)


# --- EJERCICIO 14 ---
# Repetí "ja" 5 veces y imprimí el resultado.
print("ja" * 5)


# --- EJERCICIO 15 ---
# Verificá si la letra "x" está en el string "expresión". Imprimí True/False.
s = "expresión"
print("x" in s)


# --- EJERCICIO 16 ---
# Usá un f-string para mostrar: "Me llamo Alejandro y tengo 66 años".
nombre = "Alejandro"
edad = 66
print(f"Me llamo {nombre} y tengo {edad} años")


# --- EJERCICIO 17 ---
# Usá un f-string para mostrar el resultado de 15 + 27 directamente.
a, b = 15, 27
print(f"La suma es {a + b}")


# --- EJERCICIO 18 ---
# Recorré el string "python" con un for e imprimí cada carácter en una línea.
for c in "python":
    print(c)


# --- EJERCICIO 19 ---
# Contá cuántas vocales "a" hay en "banana".
s = "banana"
print(s.count("a"))


# --- EJERCICIO 20 ---
# Reemplazá todas las "a" por "o" en "banana".
s = "banana"
print(s.replace("a", "o"))