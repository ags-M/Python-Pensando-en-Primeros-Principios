# ============================================================
#  EJERCICIO 18 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Dada una lista de números, encontrar el mayor sin usar max().
# ============================================================
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
lista = [23, 45, 12, 67, 34, 89, 5]
"""
🧠 Analogía de la vida real
Imaginate que estás en una fila de 7 personas con carteles con números: 23, 45, 12, 67, 34, 89, 5.

Te dan una hoja y un lápiz. La regla es: no podés ver todos los carteles a la vez. 
Solo podés mirar una persona a la vez, de izquierda a derecha.

¿Cómo encontrás el número más grande?

+--------+-----------------------------------------------------------+
| PASO   | QUÉ HACÉS                                                 |
+--------+-----------------------------------------------------------+
| 1      | Mirás al PRIMERO y anotás su número como "el mayor       |
|        | hasta ahora". (23)                                        |
| 2      | Pasás al SEGUNDO. Comparás: ¿45 es mayor que 23?          |
|        |   Sí → tachás 23 y anotás 45.                             |
|        |   No → seguís con el que tenías.                          |
| 3      | Pasás al TERCERO. ¿12 > 45? No → no cambiás nada.         |
| 4      | Pasás al CUARTO. ¿67 > 45? Sí → anotás 67.                |
| ...    | Repetís hasta el final.                                   |
| FIN    | El número anotado es el mayor.                            |
+--------+-----------------------------------------------------------+
.

🔑 El patrón clave (esto es lo que tenés que registrar)
Este es un patrón acumulador con comparación. Tiene 3 piezas fijas:

python
# PIEZA 1: inicializar el "campeón" con el PRIMER elemento
mayor = lista[0]

# PIEZA 2: recorrer el RESTO de la lista
for numero in lista:
    # PIEZA 3: comparar y actualizar si corresponde
    if numero > mayor:
        mayor = numero
¿Por qué arranco en lista[0] y no en 0?

Porque si la lista tiene números negativos (ej: [-5, -2, -8]), arrancar en 0 te daría como resultado 0, ¡que no está ni en la lista! Arrancar con el primer elemento real garantiza que el "campeón" sea siempre un valor que existe.

text
+---------------------------+----------------------------------------+
| INICIALIZACIÓN            | RESULTADO con [-5, -2, -8]             |
+---------------------------+----------------------------------------+
| mayor = 0                 | 0  ❌ (no está en la lista)            |
| mayor = lista[0]  (= -5)  | -2 ✅ (correcto)                       |
+---------------------------+----------------------------------------+
⚠️ Trampa común (la que te iba a hacer fallar)
text
+-------------------------------+--------------------------------------+
| ERROR TÍPICO                  | POR QUÉ FALLA                        |
+-------------------------------+--------------------------------------+
| Comparar contra 0             | Falla con listas de negativos        |
| Recorrer con range(len(...))  | Funciona, pero es más verboso        |
|                              | que recorrer la lista directo        |
| Poner el if ANTES del for     | SyntaxError / lógica rota            |
| Olvidar actualizar mayor      | Devuelve siempre el primer elemento  |
+-------------------------------+--------------------------------------+
✍️ Ahora te toca a vos — andamiaje paso a paso
No te doy el código final, pero te dejo la estructura con los huecos para que la completes. Copiala en tu editor y rellená:

python
lista = [23, 45, 12, 67, 34, 89, 5]

# PASO 1: el campeón arranca siendo el primero
mayor = ______

# PASO 2: recorro TODA la lista (sí, incluso el primero otra vez:
# no pasa nada, la comparación es contra sí mismo y no cambia)
for numero in ______:
    # PASO 3: si encuentro uno más grande, lo corono
    if ______ > ______:
        mayor = ______

print(f"El mayor es: {mayor}")
Preguntas para que te guíes (respondelas mentalmente):

¿Qué va en mayor = ______? → El primer elemento de la lista. ¿Cómo se accede al primero? Con índice [0].

¿Qué va en for numero in ______? → La lista completa.

En el if, ¿qué comparás contra qué? → El numero actual contra el mayor que tenés guardado.

Si el numero es más grande, ¿qué asignás? → mayor = numero.

🧪 Cuando lo tengas, probalo con estos casos
text
+-----------------------------+----------------+
| LISTA                       | RESULTADO      |
+-----------------------------+----------------+
| [23, 45, 12, 67, 34, 89, 5] | 89             |
| [1, 2, 3]                   | 3              |
| [-5, -2, -8]                | -2             |
| [42]                        | 42             |
| [7, 7, 7]                   | 7              |
+-----------------------------+----------------+
El caso [-5, -2, -8] es el que te va a decir si inicializaste bien. Si te da 0, arrancaste mal.

🎯 Por qué este ejercicio importa
Este patrón "inicializar con el primero → recorrer → comparar → actualizar" es la base de:

Encontrar el mínimo (mismo patrón, if numero < menor)

Encontrar el promedio (acumulás suma y contás)

Buscar un elemento que cumpla una condición

Filtrar (Lección 6)

Lo vas a reusar toda la carrera. Por eso vale la pena que lo escribas vos, no que lo copies.

📊 Estado actual
text
+-------------------------+------------------------------------------+
| CAMPO                   | VALOR                                    |
+-------------------------+------------------------------------------+
| Módulo en curso         | 1 — Fundamentos                          |
| Lección en curso        | 5 — Bucles: while y for                  |
| Tema específico         | for + patrón acumulador/comparación      |
| Ejercicio en curso      | #18 — Mayor sin max()  ⏳ EN PROGRESO    |
| Última tarea completada | Ejercicio conteo de palabras ✅          |
| Próximo hito            | Resolver #18 → cerrar Lección 5          |
+-------------------------+------------------------------------------+
Eso es todo. Ese es el algoritmo. No hay magia.

🔑 El patrón clave (esto es lo que tenés que registrar)
Este es un patrón acumulador con comparación. Tiene 3 piezas fijas:
+----------------------+------------------------------------------------------------+
| SECCIÓN              | CONTENIDO                                                  |
+----------------------+------------------------------------------------------------+
|
| 1. Descompasicion
+---------------------+-------------------------------------------------------------+
| 1.Guardar los datos | lista = [23, 45, 12, 67, 34, 89, 5]                         |
| 2.Tener un candidato| mayor = lista[0] quien sera el mayor?                       |
| 3. Recorrer         | for numero in lista:                                        |
| 4. Comparar         | if numero > mayor:                                          |
| 5. Actualizar       | mayor = numero                                              |
| 6. Comunicar        | print(f"El mayor es: {mayor}")                              |
+---------------------+-------------------------------------------------------------+
| 2. REGISTRO DE       | Patrón usado: "acumulador con comparación".                |
|    PATRONES          |   inicializar → recorrer → if comparar → actualizar        |
|                      | ✅ Es el mismo esqueleto del ejercicio de conteo, pero     |
|                      |    cambiando el `+= 1` por un `if + asignación`.           |
|                      | 🔑 Patrón nuevo registrado: "n_mayor" (running max/min).   |
|                      |                                                            |
+----------------------+------------------------------------------------------------+
| 4. ABSTRACTIÓN       | Generalizaste bien: no escribiste "el mayor de ESTA        |
|                      | lista", escribiste un algoritmo que sirve para CUALQUIER   |
|                      | lista de números comparables.                              |
|                      | 💡 Abstracción pendiente: ¿y si la lista viene VACÍA?      |
|                      |    `lista[0]` lanzaría IndexError. Un Pythonista           |
|                      |    experimentado agrega un `if not lista:` antes. Eso      |
|                      |    es abstracción de casos borde                           |
+----------------------+------------------------------------------------------------+
| 5. DISEÑO DEL        | Orden lógico y eficiente:                                  |
|    ALGORITMO         |   1. inicializar con el primero (O(1))                     |
|                      |   2. un solo recorrido (O(n))                              |
|                      |   3. comparación por elemento (O(1) cada una)              |
|                      |   → Complejidad total O(n). Óptimo: no se puede encontrar  |
|                      |     el máximo sin mirar todos los elementos al menos una   |
|                      |     vez. ✅                                                 |
+----------------------+------------------------------------------------------------+
| 6. FEEDBACK          | ✅ QUÉ ESTÁ BIEN:                                          |
|    CONSTRUCTIVO      |   - Inicialización con lista[0] (la trampa de negativos    |
|                      |     la esquivaste).                                        |
|                      |   - Recorrido directo sobre la lista (no range(len())).    |
|                      |   - if y actualización en el orden correcto.               |
|                      |                                                            | 
+----------------------+------------------------------------------------------------+

"""
lista_numeros = [23, 45, 12, 67, 34, 89, 5]
# PASO 1: la busqueda del numero mayor arranca con el primero de la lista
numero_mayor = lista [0]
# PASO 2: recorro TODA la lista (sí, incluso el primero otra vez:
# no pasa nada, la comparación es contra sí mismo y no cambia)
for numero in lista_numeros:
    # PASO 3: si encuentro uno más grande, lo corono
    if numero > numero_mayor: # lo busco en la lista
        mayor_numero = numero # si es mayor entonces entra en al primt
print(f"El mayor es: {mayor_numero}")
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
"""
Tu ejercicio era sin max() a propósito, para practicar el patrón; en producción usarías max(lista).
"""
lista = [23, 45, 12, 67, 34, 89, 5]
numero_mayor = max(lista)
print(f"El mayor es: {numero_mayor}")
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

"""

🎁 Bonus: max() con key (una llave)
max() no solo sirve para números. También podés pedirle "el elemento más grande según un criterio":
"""
palabras = ["sol", "montaña", "rio", "extraordinario"]

# La palabra más LARGA (no alfabéticamente)
mas_larga = max(palabras, key=len)
print(mas_larga)  # "extraordinario"
"""
+----------------------------+------------------------------------------+
| EXPRESIÓN                       | RESULTADO                           |
+----------------------------+------------------------------------------+
| max([1, 5, 3])                  | 5                                   |
| max(["sol","montaña"], key=len) | "montaña" (más letras)              |
|                                                                       |
+----------------------------+------------------------------------------+

+---------------------+------------------------------------------+
| FUNCIÓN             | QUÉ DEVUELVE                             |
+---------------------+------------------------------------------+
| max(lista)          | UN elemento (el más grande)              |
| min(lista)          | UN elemento (el más chico)               |
| sorted(lista)       | UNA lista nueva ordenada, y              |
|                     | conserva la anterior                     |
| lista.sort()        | ordena la lista EN una nueva lista       |
|                     | no conserva la lista anterior            |
+---------------------+------------------------------------------+

"""