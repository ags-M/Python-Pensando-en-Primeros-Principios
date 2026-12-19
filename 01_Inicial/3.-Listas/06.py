"""
#! 🗑️ Método remove() en listas

¿Qué hace?
#* remove() elimina la primera aparición de un valor específico dentro de una lista.
No trabaja con índices, trabaja con valores.
Si el valor aparece varias veces, solo borra la primera.
Si el valor no existe, Python lanza un error ValueError.

============================================================
  BLOQUE 5 — remove() : eliminar por valor  (ej. 21 a 25)
============================================================
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
21. Dada `lista = [10, 20, 30, 40, 50]`, usá remove(30) para
    eliminar el valor 30. Mostrá la lista resultante.
"""
lista = [10, 20, 30, 40, 50]
lista.remove(30)
print(f"Mostrá la lista resultante: {lista}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
22. Dada `frutas = ['manzana', 'banana', 'pera', 'uva']`,
    eliminá 'banana' con remove(). Mostrá la lista.
"""
frutas = ['manzana', 'banana', 'pera', 'uva']
frutas.remove('banana')
print(f"Mostrá la lista: {frutas}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
23. Dada `lista = [1, 2, 3, 2, 4, 2, 5]`, usá remove(2) UNA
    sola vez. Mostrá la lista. ¿Qué pasó con los otros 2?
    Anotalo en un comentario.
"""
lista = [1, 2, 3, 2, 4, 2, 5]
lista.remove(2)
print(f"Mostrá la lista: {lista}") 
#* SALIDA DEL PRINT --> Mostrá la lista: [1, 3, 2, 4, 2, 5] #! ¿Qué pasó con los otros 2?
#! SOLO BORRO El PRIMER 2 de la lista
"""
En este ejercicio si se quiere borrar todos los numeros 2 se puede utilizar
while, Veamos:
"""
numeros = [1, 2, 3, 2, 4, 2]

# Forma segura: mientras el valor esté en la lista
while 2 in numeros: #! si se cumple la condicion mientras 2 este en numeros
    numeros.remove(2) #! se realiza remove
print(numeros)  # [1, 3, 4]

"""
NO SE PUEDE UTILIZAR en for REMOVE, veamos:

numeros = [1, 2, 3, 2, 4, 2]

for n in numeros:
    if n == 2:
        numeros.remove(n)
print(numeros)  # ❌ [1, 3, 4, 2]  ← ¡quedó un 2!

¿Por qué falla?

Cuando recorrés una lista con for, Python usa un índice interno (0, 1, 2...). 
Si borrás un elemento, la lista se achica y los índices se desplazan, 
entonces el for se "saltea" elementos.
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
24. Dada `nombres = ['Ana', 'Luis', 'Pedro', 'María']`,
    eliminá 'Luis' con remove() y luego eliminá 'María' con
    remove(). Mostrá la lista final.
"""
nombres = ['Ana', 'Luis', 'Pedro', 'María']
nombres.remove('Luis')
nombres.remove('María')
print(f"Mostrá la lista final: {nombres}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
25. Dada `letras = ['a', 'b', 'a', 'c', 'd', 'a','e']`, eliminá la
    letra 'a' con remove(). Luego, con otro remove(), eliminá
    la letra 'c'. Mostrá la lista.
"""
letras = ['a', 'b', 'a', 'c', 'd', 'a','e']
while 'a' in letras:
    letras.remove('a')
letras.remove('c')
print(f"Mostrá la lista: {letras}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
