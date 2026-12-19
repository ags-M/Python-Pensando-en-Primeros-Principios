
#! 📚 Teoría: ¿Qué hace pop()?
"""
pop() hace dos cosas a la vez:

Elimina un elemento de la lista (por su índice).
Devuelve ese elemento eliminado (para que lo puedas guardar en una variable o usarlo).
"""
"""
============================================================
  BLOQUE 6 — pop() : eliminar por índice  (ej. 26 a 30)
============================================================
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
26. Dada `lista = ['a', 'b', 'c', 'd']`, usá pop(1) para
    eliminar el elemento de índice 1. Guardá el valor
    eliminado en una variable `sacado` y mostrá `sacado` y
    la lista restante.
"""
lista = ['a', 'b', 'c', 'd']
sacado = lista.pop(1)
print(f"El elemento sacado es: {sacado}")
print(f"La lista definitiva es: {lista}")

#--------------------------------------------
print("-" * 30)
#--------------------------------------------

"""
27. Dada `nums = [10, 20, 30, 40, 50]`, usá pop() SIN
    argumento para eliminar el último elemento. Mostrá la
    lista resultante.
"""
nums = [10, 20, 30, 40, 50]
numero = nums.pop() #! elimina el ultimo numero de la lista
print(f"La lista resultante definitiva ahora es: {nums}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
28. Dada `lista = [1, 2, 3, 4, 5]`, usá pop(0) para eliminar
    el primer elemento. Mostrá la lista.
"""
lista = [1, 2, 3, 4, 5]
numero = lista.pop(0)
print(f"La lista resultante es: {lista}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
29. Dada `palabras = ['hola', 'mundo', 'desde', 'python']`,
    eliminá el último elemento con pop() y guardalo en una
    variable `ultima`. Mostrá `ultima` y la lista restante.
"""
palabras = ['hola', 'mundo', 'desde', 'python']
ultima = palabras.pop()
print(f"La ultima de la lista palabras es: {ultima}")
print(f"La lista restante es: {palabras}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
30. Dada `lista = [100, 200, 300, 400, 500]`, usá pop()
    (sin argumento) con while para eliminar los
    últimos elementos. Mostrá la lista final.
"""
lista = [100, 200, 300, 400, 500]
contador = 0
while lista:
    ultimo = lista.pop() # ! siempre saca el ultimo índice
    contador +=1 
    #* al final queda [] lista vacia
    print(f"Iteracion: {contador} --> Imprime el ultimo elemento que sacas de la lista {ultimo}")
print(f"La lista quedo como: {lista} vacía, al sacar todos los elementos con pop()")







#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
