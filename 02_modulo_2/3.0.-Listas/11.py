
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
============================================================
  BLOQUE 10 — sorted() : ordenar sin modificar la original
         (ej. 46 a 50)
============================================================

46. Dada `nums = [5, 2, 8, 1, 9, 3]`, usá sorted() para
    obtener una lista nueva ordenada SIN modificar la original.
    Mostrá ambas listas para verificar.
"""
nums = [5, 2, 8, 1, 9, 3]
nueva_nums = sorted(nums)
print(f"La nueva lista ordenada es: {nueva_nums}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
47. Dada `nums = [5, 2, 8, 1, 9, 3]`, usá sorted(nums,
    reverse=True) para obtener una lista nueva ordenada de
    mayor a menor. Mostrá la nueva lista y la original.
"""
nums = [5, 2, 8, 1, 9, 3]
nueva_nums = sorted(nums, reverse=True)
print(f"La nueva lista ordenada es: {nueva_nums}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
48. Dada `palabras = ['banana', 'damasco', 'kiwi', 'cereza', 'frutilla', 'manzana', 'pera', 'uva']`,
    usá sorted() para obtener una lista nueva ordenada
    alfabéticamente. Mostrá ambas listas.
"""
palabras = ['banana', 'damasco', 'kiwi', 'cereza', 'frutilla', 'manzana', 'pera', 'uva']
palabras_ordenadas = sorted(palabras)
print(f"La lista palabras ordenadas es: {palabras_ordenadas}")
print(f"La lista original: palabras es: {palabras}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
49. Dada `nums = (5, 2, 8, 1, 9, 3)` (OJO: es una TUPLA, no
    una lista), usá sorted() para obtener una lista ordenada.
    Mostrá el resultado y su tipo con type().
"""
nums = (5, 2, 8, 1, 9, 3)
nums_ord = sorted(nums)
print(f"La tupla ordenada es: {nums_ord}")
print(type(nums)) #! salida TUPLA
print(type(nums_ord)) #^ salida LISTA
#--------------------------------------------
print("-" * 30)
#--------------------------------------------
"""
Explicacion: 

Pasa de tupla a lista porque la función integrada sorted() en Python está diseñada 
por defecto para devolver siempre una nueva lista, sin importar qué tipo de iterable 
le pases (tupla, string, set, etc.).

¿Por qué Python hace esto?

Las tuplas son inmutables: No se pueden modificar ni reordenar en su lugar.
Estándar de salida: Al ordenar, Python necesita crear una nueva secuencia. 
Los diseñadores de Python eligieron que esa nueva secuencia sea siempre una lista, 
ya que es la estructura ordenada más flexible y útil para seguir manipulando datos.

¿Cómo obtener una tupla ordenada?

Si necesitás que el resultado final siga siendo una tupla, 
debés convertirlo explícitamente envolviendo el sorted() con tuple().
Acá tenés el código corregido para mostrar ambas opciones:

"""
# Datos originales
nums = (5, 2, 8, 1, 9, 3)

# OPCIÓN A: Comportamiento por defecto de sorted() -> Devuelve LISTA
nums_ord_lista = sorted(nums)
print(f"Tipo con sorted() solo: {type(nums_ord_lista)}")  # <class 'list'>
print(f"Contenido: {nums_ord_lista}")

# OPCIÓN B: Convertir el resultado de nuevo a TUPLA
nums_ord_tupla = tuple(sorted(nums))
print(f"Tipo con tuple(sorted()): {type(nums_ord_tupla)}")  # <class 'tuple'>
print(f"Contenido: {nums_ord_tupla}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
50. Dada `palabras = ['python', 'lenguaje', 'progracion', 'interpretable']`,
    usá sorted() con el parámetro `key=len` para ordenarlas
    por longitud (de la más corta a la más larga). Mostrá el
    resultado.
"""
palabras = ['python', 'VSC', 'progracion', 'interpretable', 'tabla', 'string']
#^ Ordenamos usando la longitud como criterio
palabras_ordenadas = sorted(palabras, key=len) 
#! Parámetro key explicacion: Por defecto, sorted() ordena alfabéticamente. 
#! El parámetro key nos permite cambiar ese criterio. Le dice a Python: 
#! "Antes de comparar, aplicá esta función: conta cada elemento de la palabra y usá ese resultado para ordenar".
print(f"Se ordena por longuitud de las palabras usando key=len: {palabras_ordenadas}")
a = len("python")
b = len("VSC") 
c = len("programacion")
d = len("interpretable")
e = len('tabla')
f = len("string")

print(f"Letras-> python tiene: {a} , VSC: {b}, programacion: {c}, interpretable: {d}, tabla: {e} y string: {f} ")



#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
