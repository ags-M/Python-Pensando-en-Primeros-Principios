#__________________________________________________________

#!🔢 Indexado: acceder a un elemento:
"""
Cada elemento tiene un índice que empieza en 0.
"""
frutas = ["manzana", "banana", "pera", "uva"]

print(frutas[0])   # "manzana"  (primer elemento)
print(frutas[2])   # "pera"     (tercer elemento)

# Índices negativos: cuentan desde el final
print(frutas[-1])  # "uva"      (último elemento)
print(frutas[-2])  # "pera"     (penúltimo)
"""
Cómo saber la cantidad de indices disponibles:
modo 1: 
"""
frutas = ["manzana", "banana", "pera", "uva"] #! 0: manzana, 1: banana, 2: pera y 3: uva
ultimo_indice = len(frutas) - 1
print(f"La cantidad de elemenos indexados va del 0 al: {ultimo_indice}")
"""
modo 2:
"""
print(list(range(len(frutas))))  # [0, 1, 2, 3, 4]

#__________________________________________________________

#!🔪 Slicing: obtener sublistas ***rebanadas***
"""
Sintaxis: lista[inicio:fin:paso]
inicio: índice donde empieza (incluido).
fin: índice donde termina (NO incluido).
paso: salto entre elementos (opcional, por defecto 1). 
"""
numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(numeros[2:6])     # [2, 3, 4, 5]#*Posiciones: Empieza en el índice 2 y termina antes del índice 6.
print(numeros[:4])      # [0, 1, 2, 3]  (desde el inicio, hasta el 4 exclusive)
print(numeros[5:])      # [5, 6, 7, 8, 9]  (incia desde 5 (inclusive) hasta el final)
print(numeros[::2])     # [0, 2, 4, 6, 8]  (salta cada 2)
print(numeros[::-1])    # [9, 8, 7, ..., 0]  (invertida = inicia de atras para adelante)

"""
Ejercicio para diferenciar: Buscar VALOR vs ÍNDICE:

obtener todas las temperaturas desde 37.2 en adelante:
"""
temperaturas = [36.5, 37.0, 36.8, 37.2, 36.9, 37.5, 36.7]
"""
Paso 1: Encontrá el índice del valor 37.2 (usá .index())
"""
indice_37_2 = temperaturas.index(37.2)
print(f"El valor 37.2 está en el índice: {indice_37_2}")#! respuesta es el indice 3
"""
Paso 2: Usá ese índice para hacer el slice
"""
desde_37_2 = temperaturas[indice_37_2:] #! toma desde 37.2 que es el indice 3 en adelante hasta el final
print(f"Temperaturas desde 37.2: {desde_37_2}")
#* Regla: Los slices SIEMPRE usan posiciones (índices enteros), nunca valores contenidos en la lista.

#___________________________________________________________

#! 🛠️ Métodos más usados:

lista = [10, 20, 30]

# Agregar al final
lista.append(40)          # [10, 20, 30, 40]

# Insertar en una posición específica
lista.insert(1, 15)       # [10, 15, 20, 30, 40]

# Eliminar por valor (borra la PRIMERA coincidencia)
lista.remove(15)          # [10, 20, 30, 40]

# Eliminar por índice y devolver el valor
x = lista.pop(2)          # x = 30, lista = [10, 20, 40]

# Eliminar el último elemento
lista.pop()               # lista = [10, 20]

# Ordenar (modifica la lista original)
lista = [3, 1, 4, 1, 5]
lista.sort()              # [1, 1, 3, 4, 5]
lista.sort(reverse=True)  # [5, 4, 3, 1, 1]

# Invertir
lista.reverse()           # invierte el orden actual

# Longitud
len(lista)                # cantidad de elementos

#_________________________________________________________________


#! 🔄 Recorrer una lista con for:

colores = ["rojo", "verde", "azul"]

# Forma 1: recorrer los elementos
for c in colores:
    print(c)

# Forma 2: recorrer con índice
for i in range(len(colores)):
    print(i, colores[i])

# Forma 3 (la más pythonic): enumerate
for i, c in enumerate(colores):
    print(i, c)
#_________________________________________________________________

#! 🛠️ Utilizar extend() diferencia con append()

lista1 = [1, 2, 3]
lista2 = [4, 5, 6]

#* append() agrega el objeto completo como UN solo elemento (crea una lista anidada)
lista1.append(lista2)  
print(lista1)  # Resultado: [1, 2, 3, [4, 5, 6]]

#? extend() toma los elementos de lista2 y los agrega INDIVIDUALMENTE al final
lista1 = [1, 2, 3] # Resetamos la lista
lista1.extend(lista2)  
print(lista1)  # Resultado: [1, 2, 3, 4, 5, 6]

#! 📚 Teoría: sorted() — Ordenar sin modificar la original
#* Entender qué hace sorted(), en qué se diferencia de .sort() y cuándo conviene usar cada uno.
numeros = [5, 2, 8, 1, 9]

# sorted() crea una lista NUEVA
ordenados = sorted(numeros)

print(ordenados)  # [1, 2, 5, 8, 9]   ← lista nueva
print(numeros)    # [5, 2, 8, 1, 9]   ← original INTACTA
"""
+------------------------+---------------------------------------+-----------------+
| Característica         | sorted(x)                             | x.sort()        |
+------------------------+---------------------------------------+-----------------+
| Tipo                   | Función                               | Método de lista |
| ¿Modifica el original? | ❌ No                                 | ✅ Sí           |
| ¿Qué devuelve?         | Lista nueva                           | None            |
| ¿Funciona con tuplas?  | ✅ Sí                                 | ❌ No           |
| ¿Funciona con strings? | ✅ Sí (devuelve lista de caracteres)  | ❌ No           |
+------------------------+---------------------------------------+-----------------+
"""
#*💡 La regla práctica

#! Si usás .sort(), NO lo asignes a una variable. Solo ejecutalo:
numeros.sort()
print(numeros)  # Acá ves la lista ordenada

#! Si querés guardar el resultado en una variable, usá sorted():
ordenados = sorted(numeros)
print(ordenados)  # Acá ves la lista nueva ordenada

"""
#! 📊 Resumen
+----------------------------------------+-----------------+------------------------------------------+
| Operación                              | ¿Qué devuelve?  | ¿Qué pasa con la lista?                  |
+----------------------------------------+-----------------+------------------------------------------+
| resultado = numeros.sort()             | None            | Se ordena (efecto interno)               |
| print(numeros.sort())                  | None            | Se ordena, pero imprimís None            |
| numeros.sort(); print(numeros)         | No capturás nada| Se ordena e imprimís la lista            |
+----------------------------------------+-----------------+------------------------------------------+

"""
#! 🔑 La diferencia entre "efecto" y "valor devuelto"
"""
Cuando ejecutás numeros.sort(), pasan dos cosas separadas:

EFECTO: La lista numeros se ordena (cambia internamente).
VALOR DEVUELTO: El método devuelve None (no devuelve la lista ordenada).

La variable captura solo el valor devuelto, no el efecto.
____________________________________________________________________________________


📚 Teoría: ¿Qué hace pop()?

pop() hace dos cosas a la vez:
Elimina un elemento de la lista (por su índice).
Devuelve ese elemento eliminado (para que lo puedas guardar en una variable o usarlo).
"""

elemento = lista.pop()        # sin argumento → elimina el último
elemento = lista.pop(i)       # con índice i → elimina el elemento en la posición i

#! Detalle clave: pop() trabaja con índices, no con valores. Si querés eliminar por valor, usás remove().

#* Caso 1: pop() sin argumento (elimina el último)

frutas = ["manzana", "banana", "pera", "uva"]
ultima = frutas.pop()      # elimina "uva" y la guarda en 'ultima'
print(ultima)              # "uva"
print(frutas)              # ["manzana", "banana", "pera"]

#* Caso 2: pop(i) con índice específico

numeros = [10, 20, 30, 40, 50]
x = numeros.pop(2)         # elimina el elemento en el índice 2 (que es 30)
print(x)                   # 30
print(numeros)             # [10, 20, 40, 50]

#* Caso 3: usar pop() dentro de una expresión 

pila = [1, 2, 3, 4]

print(pila.pop())          # imprime 4 y lo elimina por ser el ultimo
print(pila)                # [1, 2, 3]

#* Caso 4: usar pop() para vaciar una lista poco a poco

cola = ["A", "B", "C"]
while cola:
    print(cola.pop(0))     # siempre saca el primero (índice 0)
# imprime: A, B, C
# al final cola queda [] lista vacia

#! EJemplo diferencia con pop y remove:

lista = [10, 20, 30, 20]

lista.pop(1)        # elimina el elemento en índice 1 → 20
# lista queda: [10, 30, 20] , ademas pop() modifica la lista original 

lista.remove(20)    # elimina la PRIMERA aparición del valor 20
# lista queda: [10, 30]
