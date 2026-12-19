# ============================================
# BLOQUE 2: INTERMEDIO — STRINGS
# split/join, find/index, startswith/endswith,
# f-strings con formato
# ============================================


# --- EJERCICIO 21 ---
# Dividí el string "uno, dos, tres, cuatro" por ", " y guardalo en una lista.
s = "uno, dos, tres, cuatro"
print(s.split(", "))


# --- EJERCICIO 22 ---
# Uní la lista ["hola", "mundo", "python"] con guiones.
lista = ["hola", "mundo", "python"]
print("-".join(lista))


# --- EJERCICIO 23 ---
# Encontrá el índice de la primera aparición de "mundo" en "hola mundo mundo".
s = "hola mundo mundo"
print(s.find("mundo"))


# --- EJERCICIO 24 ---
# Encontrá el índice de la ÚLTIMA aparición de "mundo" en el string anterior.
print(s.rfind("mundo"))


# --- EJERCICIO 25 ---
# Usá .index("z") sobre "hola" y capturá el error con try/except.
try:
    "hola".index("z")
except ValueError as e:
    print("Error capturado:", e)


# --- EJERCICIO 26 ---
# Verificá si "archivo.py" empieza con "archivo" y termina con ".py".
s = "archivo.py"
print(s.startswith("archivo"), s.endswith(".py"))


# --- EJERCICIO 27 ---
# Contá cuántas veces aparece la palabra "la" en "la casa de la loma".
s = "la casa de la loma"
print(s.count("la"))


# --- EJERCICIO 28 ---
# Reemplazá "gato" por "perro" en "el gato come pescado, el gato duerme".
s = "el gato come pescado, el gato duerme"
print(s.replace("gato", "perro"))


# --- EJERCICIO 29 ---
# Usá partition("_") sobre "usuario_contraseña_extra". Imprimí la tupla resultante.
s = "usuario_contraseña_extra"
print(s.partition("_"))


# --- EJERCICIO 30 ---
# Dado un string con espacios múltiples "  hola    mundo  " limpialo y capitalizalo.
s = "  hola    mundo  "
print(" ".join(s.split()).capitalize())


# --- EJERCICIO 31 ---
# Formateá el número 3.14159 a 2 decimales con f-string.
pi = 3.14159
print(f"{pi:.2f}")


# --- EJERCICIO 32 ---
# Mostrá el número 1234567 con separador de miles.
n = 1234567
print(f"{n:,}")


# --- EJERCICIO 33 ---
# Mostrá 0.857 como porcentaje sin decimales.
valor = 0.857
print(f"{valor:.0%}")


# --- EJERCICIO 34 ---
# Mostrá el número 255 en hexadecimal y en binario con f-strings.
n = 255
print(f"Hex: {n:x}, Bin: {n:b}")


# --- EJERCICIO 35 ---
# Rellená con ceros a la izquierda el número 42 hasta 6 dígitos.
n = 42
print(f"{n:06d}")


# --- EJERCICIO 36 ---
# Alineá a la derecha el string "total" en un ancho de 15.
s = "total"
print(f"{s:>15}")


# --- EJERCICIO 37 ---
# Centrá el string "FIN" en un ancho de 20 usando asteriscos como relleno.
s = "FIN"
print(f"{s:*^20}")


# --- EJERCICIO 38 ---
# Usá el modo debug de f-string (Python 3.8+) para mostrar la variable x=42.
x = 42
print(f"{x=}")


# --- EJERCICIO 39 ---
# Dada una lista de palabras, imprimí cada una con su longitud usando f-string.
palabras = ["python", "es", "genial"]
for p in palabras:
    print(f"{p:<10} -> {len(p)} caracteres")


# --- EJERCICIO 40 ---
# Validá si un string contiene solo dígitos: "12345" y "123a5".
s1 = "12345"
s2 = "123a5"
print(s1.isdigit(), s2.isdigit())