
"""
📌 Método insert() en listas
🎯 ¿Qué hace?

insert() agrega un elemento en una posición específica de la lista, 
desplazando los demás elementos hacia la derecha

#! 🔧 Sintaxis
lista.insert(indice, elemento)

============================================================
  BLOQUE 4 — insert() : insertar en una posición  (ej. 16 a 20)
============================================================
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
16. Dada `nombres = ['Ana', 'Pedro', 'Luis']`, usá insert()
    para agregar 'María' en la posición 1. Mostrá la lista.
"""
nombres = ['Ana', 'Pedro', 'Luis'] #! recordar 0 1 2 3 etc.
nombres.insert(1, 'María')
print(f"Se agrega 'María' en la posición 1: {nombres}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
17. Dada `numeros = [10, 30, 50]`, usá insert() para agregar:
    - el 20 en la posición 1
    - el 40 en la posición 3
    Mostrá la lista final (debe quedar [10, 20, 30, 40, 50]).
"""
numeros = [10, 30, 50]
numeros.insert(1, 20)
numeros.insert(3, 40)
print(f"La lista final: {numeros}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
18. Dada `palabras = ['hola', 'mundo']`, usá insert() para
    agregar 'desde' en la posición 1 y 'python' al final
    (posición 3). Mostrá la lista.
"""
palabras = ['hola', 'mundo']
palabras.insert(1, 'desde')
palabras.insert(3, 'python')
print(f"Mostrá la lista: {palabras}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
19. Empezá con `lista = [1, 2, 3, 4, 5]`. Usá insert(0, 0)
    para agregar un 0 al principio. Mostrá la lista.
"""
lista = [1, 2, 3, 4, 5]
lista.insert(0, 0)
print(f"Mostrá la lista: {lista}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
20. Dada `letras = ['a', 'c', 'e']`, usá insert() para
    agregar 'b' entre 'a' y 'c', y 'd' entre 'c' y 'e'.
    La lista final debe quedar ['a', 'b', 'c', 'd', 'e'].
    Mostrá la lista.
"""
letras = ['a', 'c', 'e']
letras.insert(1,'b')
letras.insert(3, 'd')
print(f"Mostrá la lista: {letras}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

