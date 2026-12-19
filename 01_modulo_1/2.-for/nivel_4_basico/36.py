# ============================================================
#  EJERCICIO 36 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Contar cuántas palabras tienen más de 5 letras en una frase.
# ============================================================

frase = "La medicina neonatal requiere dedicacion y conocimiento"
contador = 0

for palabra in frase.split():
    if len(palabra) > 5:
        contador = contador + 1
        print(f"La palabra {palabra} tiene {len(palabra)} letras")

print(f"El total de palabras es de: {contador}")

"""
📌 Explicación línea por línea:

frase.split() → separa la frase en palabras (una lista).
for palabra in ... → recorre cada palabra.
len(palabra) > 5 → verifica si tiene más de 5 letras.
contador = contador + 1 → suma 1 cada vez que se cumple.
print("Total:", contador) → muestra el resultado final.

"""