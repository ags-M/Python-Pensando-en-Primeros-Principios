#__________________________________________________________
"""
LISTAS EN PYTHON — RESUMEN TEÓRICO
===================================

1. DEFINICIÓN
- Colección ORDENADA y MODIFICABLE de elementos.
- Se definen con corchetes []: mi_lista = [1, 2, 3]
- Permiten elementos repetidos y de distintos tipos.
- Son MUTABLES: se pueden modificar después de crearlas.

2. CREACIÓN
mi_lista = [1, 2, 3]           # forma explícita
lista_vacia = []               # lista vacía
desde_string = list("abc")     # desde string -> ['a', 'b', 'c']
desde_tupla = list((1, 2, 3))  # desde tupla -> [1, 2, 3]
desde_rango = list(range(5))   # desde range -> [0, 1, 2, 3, 4]

3. ACCESO POR ÍNDICE
mi_lista = ["a", "b", "c", "d", "e"]
mi_lista[0]        -> 'a'      (primer elemento)
mi_lista[-1]       -> 'e'      (último elemento)
mi_lista[2]        -> 'c'      (tercer elemento)
mi_lista[-2]       -> 'd'      (penúltimo elemento)

4. SLICING (obtener sublistas)
mi_lista = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
mi_lista[2:5]      -> [2, 3, 4]       (índice 2 al 4, fin exclusivo)
mi_lista[:3]       -> [0, 1, 2]       (desde el inicio hasta índice 2)
mi_lista[4:]       -> [4, 5, 6, 7, 8, 9]  (desde índice 4 hasta el final)
mi_lista[::2]      -> [0, 2, 4, 6, 8] (cada 2 elementos)
mi_lista[::-1]     -> [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] (invertida)
mi_lista[1:7:2]    -> [1, 3, 5]       (desde 1 hasta 6, de a 2)

5. MODIFICACIÓN (listas son MUTABLES)
mi_lista = [1, 2, 3, 4, 5]
mi_lista[0] = 99         -> [99, 2, 3, 4, 5]
mi_lista[1:3] = [20, 30] -> [99, 20, 30, 4, 5]

6. MÉTODOS PARA AGREGAR ELEMENTOS
mi_lista = [1, 2, 3]
mi_lista.append(4)           -> [1, 2, 3, 4]      (agrega al final)
mi_lista.insert(1, 99)       -> [1, 99, 2, 3, 4]  (inserta en posición 1)
mi_lista.extend([5, 6])      -> [1, 99, 2, 3, 4, 5, 6]  (agrega varios al final)

7. MÉTODOS PARA ELIMINAR ELEMENTOS
mi_lista = [1, 2, 3, 4, 5]
mi_lista.remove(3)           -> [1, 2, 4, 5]      (elimina primera aparición del valor)
mi_lista.pop()               -> [1, 2, 4]         (elimina y devuelve el último)
mi_lista.pop(1)              -> [1, 4]            (elimina y devuelve el del índice 1)
mi_lista.clear()             -> []                (vacía la lista)
del mi_lista[0]              -> [4]               (elimina por índice, no devuelve nada)

8. MÉTODOS DE ORDENAMIENTO
mi_lista = [3, 1, 4, 1, 5, 9]
mi_lista.sort()              -> [1, 1, 3, 4, 5, 9]    (ordena in-place, ascendente)
mi_lista.sort(reverse=True)  -> [9, 5, 4, 3, 1, 1]    (ordena descendente)
mi_lista.reverse()           -> invierte el orden actual
sorted(mi_lista)             -> devuelve lista nueva ordenada (no modifica la original)

9. MÉTODOS DE BÚSQUEDA Y CONTEO
mi_lista = ["a", "b", "a", "c", "a"]
mi_lista.count("a")          -> 3       (cuántas veces aparece "a")
mi_lista.index("b")          -> 1       (índice de la primera aparición)
"a" in mi_lista              -> True    (verifica pertenencia)
"a" not in mi_lista          -> False

10. OPERACIONES BÁSICAS
- Concatenación:  [1, 2] + [3, 4]      -> [1, 2, 3, 4]
- Repetición:     [0] * 5              -> [0, 0, 0, 0, 0]
- Longitud:       len([1, 2, 3])       -> 3
- Mínimo/Máximo:  min([3, 1, 4])       -> 1
                  max([3, 1, 4])       -> 4
- Suma:           sum([1, 2, 3, 4])    -> 10

11. RECORRIDO CON FOR
mi_lista = ["a", "b", "c"]

# Recorrer elementos:
for elemento in mi_lista:
    print(elemento)

# Recorrer con índice:
for i in range(len(mi_lista)):
    print(i, mi_lista[i])

# Recorrer con enumerate (más pythonic):
for i, elemento in enumerate(mi_lista):
    print(i, elemento)

12. LISTAS ANIDADAS (matrices)
matriz = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]
matriz[0]        -> [1, 2, 3]    (primera fila)
matriz[0][1]     -> 2            (fila 0, columna 1)
matriz[2][2]     -> 9            (fila 2, columna 2)

13. COPIA DE LISTAS (¡cuidado!)
lista1 = [1, 2, 3]
lista2 = lista1              # NO copia, ambas apuntan a la misma lista
lista2.append(4)             # modifica también a lista1

# Formas correctas de copiar:
lista2 = lista1.copy()       # método copy()
lista2 = lista1[:]           # slicing completo
lista2 = list(lista1)        # constructor list()

14. COMPRENSIÓN DE LISTAS (tema avanzado, Lección 9)
# Forma tradicional:
cuadrados = []
for x in range(5):
    cuadrados.append(x ** 2)

# Con comprensión (más pythonic):
cuadrados = [x ** 2 for x in range(5)]

# Con filtro:
pares = [x for x in range(10) if x % 2 == 0]

15. FUNCIONES ÚTILES QUE TRABAJAN CON LISTAS
len(mi_lista)         -> longitud
sorted(mi_lista)      -> devuelve nueva lista ordenada
reversed(mi_lista)    -> devuelve iterador invertido
list(zip(l1, l2))     -> combina dos listas en pares
list(map(func, l))    -> aplica función a cada elemento
list(filter(func, l)) -> filtra elementos según función

16. CUÁNDO USAR LISTAS
- Cuando necesitás una colección ORDENADA y MODIFICABLE.
- Cuando necesitás agregar/quitar elementos frecuentemente.
- Cuando permitís elementos repetidos.
- Para pilas (stack) y colas (queue) simples.

17. DIFERENCIAS CLAVE CON OTRAS COLECCIONES
- vs Tupla:  lista es mutable, tupla es inmutable
- vs Set:    lista permite repetidos y mantiene orden, set no
- vs Dict:   lista usa índices numéricos, dict usa claves

18. ERRORES COMUNES
- IndexError: acceder a un índice que no existe
  mi_lista = [1, 2, 3]
  mi_lista[5]  -> IndexError

- ValueError: usar remove() con un valor que no existe
  mi_lista = [1, 2, 3]
  mi_lista.remove(99)  -> ValueError

- Olvidar que sort() modifica in-place y devuelve None:
  mi_lista = [3, 1, 2]
  nueva = mi_lista.sort()  # nueva es None, no la lista ordenada
  # Correcto:
  mi_lista.sort()          # modifica mi_lista
  nueva = sorted(mi_lista) # devuelve lista nueva
"""
