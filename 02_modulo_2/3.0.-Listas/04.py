
"""
============================================================
  BLOQUE 3 — append() : agregar al final  (ej. 11 a 15)
============================================================
"""
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
11. Creá una lista vacía `numeros`. Usá append() tres veces
    para agregar los valores 10, 20 y 30. Mostrá la lista final.
"""
numeros = []
numeros.append(10)
numeros.append(20)
numeros.append(30)
print(f"La lista final de numeros es: {numeros}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
12. Empezá con `frutas = ['manzana']`. Usá append() para
    agregarle, en orden: 'banana', 'pera', 'uva' y 'naranja'.
    Mostrá la lista final.
"""
frutas = ['manzana']
frutas.append('banana')
frutas.append('pera')
frutas.append('uva')
frutas.append('naranja')
print(f"La lista final es: {frutas}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
13. Creá una lista vacía `cuadrados`. Con un for que recorra
    range(1, 6), agregá con append() el cuadrado de cada número.
    Mostrá la lista al final.
"""
cuadrados = []
for i in range(1, 6): #! 1, 2, 3, 4, 5
    cuadrados.append(i ** 2)
print(f"Los cuadrados de cada numero son: {cuadrados} ")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
14. Empezá con `letras = ['a', 'b', 'c']`. Usá append() para
    agregarle la letra 'd', luego la 'e', luego la 'f'.
    Mostrá la lista después de cada append().
"""
letras = ['a', 'b', 'c']
letras.append('d')
letras.append('e')
letras.append('f')
print(f"La lista después de cada append()), es: {letras}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
15. Creá una lista vacía `pares`. Con un for que recorra
    range(2, 21, 2), agregá con append() cada número par.
    Mostrá la lista final.
"""
pares = []
for par in range(2, 21, 2):
    pares.append(par)
print(f"La lista final de pares es: {pares}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 
"""
============================================================
  BLOQUE 3-BIS  — extend() : agregar varios elementos al final
  (ej. 11-bis a 15-bis)
============================================================
"""
"""
11-bis. Creá una lista vacía `numeros`. Usá extend() para 
      agregarle los elementos de [10, 20, 30] de una sola vez. 
      Mostrá la lista final.
"""
numeros = []
elementos = [10, 20, 30]
numeros.extend(elementos)
print(f"La lista final es: {numeros}")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
12-bis. Dadas dos listas:
        frutas1 = ['manzana', 'banana']
        frutas2 = ['pera', 'uva', 'naranja']
      Usá extend() para agregar todos los elementos de frutas2 
      al final de frutas1. Mostrá frutas1.
"""
frutas1 = ['manzana', 'banana']
frutas2 = ['pera', 'uva', 'naranja']
frutas1.extend(frutas2)
print(f"La lista final de frutas1 es: {frutas1} ")

#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
13-bis. Creá una lista vacía `impares`. Usá extend() con 
      range(1, 22, 2) para agregar todos los números impares 
      del 1 al 21. Mostrá la lista final.
"""
impares = []
impares.extend(range(1, 22, 2))
print(f"Todos los números impares del 1 al 21, son: {impares}")


#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
14-bis. Dada `letras = ['a', 'b', 'c']`, usá extend() para 
      agregarle los elementos de la tupla ('d', 'e', 'f'). 
      Mostrá la lista final.
"""
letras = ['a', 'b', 'c']
tupla = ('d', 'e', 'f')
letras.extend(tupla)
print(f"La lista final es: {letras}")

#! 💡 Concepto clave:
#! extend() acepta cualquier iterable (listas, tuplas, rangos, strings, etc.) 
#! y agrega sus elementos individualmente al final de la lista.
#--------------------------------------------
print("-" * 30)
#-------------------------------------------- 

"""
15-bis. Dada `nums = [1, 2, 3]`, usá extend() para agregarle 
      los elementos de OTRA lista llamada `mas_nums = [4, 5, 6]`. 
      Después usá extend() otra vez para agregarle [7, 8, 9]. 
      Mostrá la lista final (debe quedar [1, 2, 3, 4, 5, 6, 7, 8, 9]).
"""
nums = [1, 2, 3]
mas_nums = [4, 5, 6]
mas_lista = [7, 8, 9]
nums.extend(mas_nums)
nums.extend(mas_lista)
print(f"La lista final: {nums}")

#--------------------------------------------
print("-" * 30)
#--------------------------------------------