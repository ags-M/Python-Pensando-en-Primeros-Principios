# ============================================================
#  EJERCICIO 19 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Dada una lista, crear una nueva lista solo con los números positivos.
# ============================================================

numeros = [-5, 3, -1, 0, 8, -10, 15, 4]
   
"""

descomposicion contar de la lista los numeros positivos es decir igual o mayor a cero
reconocimiento de patrones con for itero numero a numeroy busco los numeros positivos y uso sort
abstraccion solo ver los numeros positivos
diseño de algoritmo bucle for, condicional si el numero es positivo agregar a la lista vacia

"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

numeros = [-5, 3, -1, 0, 8, -10, 15, 4]
numeros.sort()#! ordenamos la lista salida [-10, -5, -1, 0, 3, 4, 8, 15]
lista_positivos =  [] # Lista vacía, no un número

for numero in numeros:
    if numero >= 0:
        lista_positivos.append(numero)  # Agregar el número positivo

print(lista_positivos) 
#! print debe estar fuera del bucle for; si se configura con indentacion el print dentro del for, 
#! le estás diciendo a Python: 
#* "Muéstrame el estado de la lista cada vez que revises un número". 
#* Por eso si pones al print identado ves la lista creciendo paso a paso en cada línea.

#--------------------------------------------
print("-" * 50)
#--------------------------------------------
#! 📘 MODO PYTHON
"""
Si sabés cuántas veces se repite → usas bucle for.
Si no sabés cuántas veces → usas el bucle while.

+------------------------------+---------------+---------------------------+
| SITUACIÓN                    | BUCLE         | POR QUÉ                   |
+------------------------------+---------------+---------------------------+
| Mostrar los números del 1    | for           | Sabés que son 10 vueltas  |
| al 10                        |               |                           |
+------------------------------+---------------+---------------------------+
| Pedir contraseña hasta que   | while         | No sabés cuántos intentos |
| sea correcta                 |               | va a tardar el usuario    |
+------------------------------+---------------+---------------------------+
| Recorrer una lista de 5      | for           | Sabés que son 5 elementos |
| nombres                      |               |                           |
+------------------------------+---------------+---------------------------+
| Leer un archivo línea por    | while         | No sabés cuántas líneas   |
| línea hasta que se termine   |               | tiene hasta leerlo        |
+------------------------------+---------------+---------------------------+
El peligro del while: si la condición nunca se hace falsa, el bucle no para nunca. 
Por eso adentro siempre tiene que pasar algo que lo haga terminar 
(ej: sumar al contador, cambiar la variable).

"""