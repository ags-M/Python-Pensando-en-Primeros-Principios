# ============================================================
#  EJERCICIO 16 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:  
# Dada la palabra "python", imprimir cada letra en mayúscula.
# ============================================================

"""
🎯 Metacognicion 
+---------------------------+----------------------------------------------------------+
| FASE                      | APLICACIÓN imprimi cada letra en mayuscula               |
+---------------------------+----------------------------------------------------------+
| 1. Descomposición         | 1. Recibimos la palabra python en minusculas             |
|                           | 2. debemos transformar cada letra en mayusculas          |
|                           | 3. Recorrer cada letra en la palabra                     |
|                           | 4. imprimir la palabra en mayusculas.                    |
+---------------------------+----------------------------------------------------------+
| 2. Reconocimiento de      | patrón lógico de recorrido con cada iteracion de for     |
|    Patrones               | dentro de la plabra                                      |
+---------------------------+----------------------------------------------------------+
| 3. Abstracción            |                                                          |
|                           | solo interesa cada letra y su modificacion               |
+---------------------------+----------------------------------------------------------+
| 4. Diseño de Algoritmos   | tomar cada letra en la palabra                           |
|                           | transformarla en mayusula                                |
|                           | imprimir                                                 |
|                           |                                                          |
|                           |                                                          |
_______________________________________________________________________________________
"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

palabra = "python"
for letra in palabra:
    print(letra.upper())

#--------------------------------------------
print("-" * 50)
#--------------------------------------------

"""
📖 El parámetro end de print()

Por defecto, print() agrega un salto de línea al final de la impresion. 
Ese salto se controla o se puede modificar con el parámetro end.
"""
"""
+--------------------------+----------------------------------------------+
| CÓDIGO                   | RESULTADO                                    |
+--------------------------+----------------------------------------------+
| print("A")               | A                                            |
| print("B")               | B  (salto de línea automático)               |
+--------------------------+----------------------------------------------+
| print("A", end=" ")      | A B C  (todos en la misma línea, separados   |
| print("B", end=" ")      | por espacio)                                 |
| print("C", end=" ")      |                                              |
+--------------------------+----------------------------------------------+
| print("A", end="")       | ABC  (sin separación)                        |
| print("B", end="")       |                                              |
| print("C", end="")       |                                              |
+--------------------------+----------------------------------------------+
"""
"""
💊 ejercicio realiza el codigo para que escriba la palabra en una sola linea
"""

palabra = "python"
for letra in palabra:
    print(letra.upper(), end="") #* dejamos tres espacios entre letras con el espaciador

print()  # ← Esto fuerza un salto de línea al final #! eso


#--------------------------------------------
print("-" * 50)
#--------------------------------------------


"""
+--------------------------+--------------------------------------------------+
| COMPORTAMIENTO           | EXPLICACIÓN                                      |
+--------------------------+--------------------------------------------------+
| print() por defecto      | Al final de cada print, agrega un salto de línea |
|                          | (end="\n"). El cursor baja a la línea siguiente. |
+--------------------------+--------------------------------------------------+
| print(..., end=" ")      | Reemplazás el salto de línea por un ESPACIO.     |
|                          | El cursor queda en la MISMA línea, esperando.    |
+--------------------------+--------------------------------------------------+
| Resultado en tu terminal | Las letras P Y T H O N se imprimen con espacios, |
|                          | pero al terminar, el cursor NO baja. El prompt   |
|                          | de la terminal aparece justo después de la "N".  |
+--------------------------+--------------------------------------------------+
"""
#! para evitar que la palabra quede pegada al prompt siguiente ponemos eso