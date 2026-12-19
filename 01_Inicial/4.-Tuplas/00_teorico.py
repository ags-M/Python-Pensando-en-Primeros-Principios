
#! 📘 Lección 7 — Tuplas  Parte 1

"""
TUPAS EN PYTHON — RESUMEN TEÓRICO
==================================

1. DEFINICIÓN
   - Colección ordenada e INMUTABLE de elementos.
   - Se definen con paréntesis (): mi_tupla = (1, 2, 3)
   - Permiten elementos repetidos y de distintos tipos.

2. INMUTABILIDAD
   - Una vez creada, NO se puede modificar (ni agregar, ni borrar, ni reasignar).
   - Esto las hace más rápidas que las listas y aptas como claves de diccionario.

3. CREACIÓN
   mi_tupla = (1, 2, 3)           # forma explícita
   mi_tupla = 1, 2, 3             # empaquetado (también válido)
   mi_tupla = tuple([1, 2, 3])    # desde una lista
   mi_tupla = tuple("abc")        # desde string -> ('a', 'b', 'c')
   tupla_vacia = ()
   tupla_un_elemento = (5,)       # OJO: la coma es obligatoria

4. ACCESO
   - Por índice:   mi_tupla[0]
   - Slicing:      mi_tupla[1:3]   -> devuelve otra tupla
   - Índices negativos: mi_tupla[-1]

5. MÉTODOS DISPONIBLES (solo 2)
   - mi_tupla.count(x)   -> cuántas veces aparece x
   - mi_tupla.index(x)   -> primer índice donde aparece x

6. OPERACIONES
   - Concatenación:  t1 + t2
   - Repetición:     t1 * 3
   - Pertenencia:    x in mi_tupla  -> True/False
   - Longitud:       len(mi_tupla)

7. DESEMPAQUETADO (unpacking)
   a, b, c = (1, 2, 3)
   a, *resto = (1, 2, 3, 4, 5)   -> a=1, resto=[2,3,4,5]

8. CUÁNDO USARLAS
   - Datos que NO deben cambiar (coordenadas, fechas, credenciales).
   - Devolver varios valores desde una función.
   - Claves de diccionarios.
   - Iterar más rápido que con listas.
"""
#! 📘 Lección 7 — Parte 2: Strings avanzados, f-strings y slicing

TEORICO_STRINGS = """
STRINGS AVANZADOS EN PYTHON — RESUMEN TEÓRICO
==============================================

1. DEFINICIÓN
- Secuencia INMUTABLE de caracteres.
- Se definen con comillas simples '...', dobles "...",
  triples '''...''' o \"\"\"...\"\"\" (multilinea).
- Cada carácter tiene un índice (empieza en 0).

2. INMUTABILIDAD
- NO se puede modificar un carácter en su lugar.
- s[0] = "X"  -> TypeError
- Para "cambiar" hay que crear un string nuevo.

3. ACCESO Y SLICING
s = "python"
s[0]        -> 'p'
s[-1]       -> 'n'
s[1:4]      -> 'yth'       (inicio, fin exclusivo)
s[:3]       -> 'pyt'
s[3:]       -> 'hon'
s[::2]      -> 'pto'       (step = 2)
s[::-1]     -> 'nohtyp'    (invierte)
s[5:1:-1]   -> 'noht'      (hacia atrás desde índice 5 hasta 2)

4. OPERADORES BÁSICOS
- Concatenación:  "hola" + " " + "mundo"
- Repetición:     "ha" * 3  -> "hahaha"
- Pertenencia:    "py" in "python"  -> True
- Longitud:       len("python")  -> 6

5. MÉTODOS DE TRANSFORMACIÓN (devuelven nuevo string)
s.upper()           -> MAYÚSCULAS
s.lower()           -> minúsculas
s.capitalize()      -> Primera letra mayúscula
s.title()           -> Primera De Cada Palabra
s.swapcase()        -> iNVERTIR mAYÚSCULAS/minÚSCULAS
s.strip()           -> quita espacios al inicio y final
s.lstrip()          -> solo izquierda
s.rstrip()          -> solo derecha

6. MÉTODOS DE BÚSQUEDA Y REEMPLAZO
s.find("x")         -> primer índice donde aparece x (-1 si no está)
s.index("x")        -> igual que find, pero lanza ValueError si no está
s.rfind("x")        -> busca desde la derecha
s.count("x")        -> cuántas veces aparece x
s.replace("a","b")  -> reemplaza todas las "a" por "b"
s.startswith("py")  -> True si empieza con "py"
s.endswith(".py")   -> True si termina con ".py"

7. MÉTODOS DE DIVISIÓN Y UNIÓN
s.split(sep)        -> divide en lista según sep (por defecto espacios)
s.split(sep, max)   -> limita la cantidad de divisiones
s.rsplit()          -> divide desde la derecha
s.partition(sep)    -> devuelve tupla (antes, sep, después)
sep.join(lista)     -> une una lista de strings con sep
                      "-".join(["a","b","c"]) -> "a-b-c"

8. MÉTODOS DE VALIDACIÓN (devuelven bool)
s.isalpha()         -> solo letras
s.isdigit()         -> solo dígitos
s.isalnum()         -> letras o dígitos
s.isspace()         -> solo espacios
s.isupper()         -> todo mayúsculas
s.islower()         -> todo minúsculas
s.istitle()         -> formato título

9. F-STRINGS (Python 3.6+)
nombre = "Ana"
edad = 30
f"Me llamo {nombre} y tengo {edad} años"

- Permiten EXPRESIONES dentro de {}:
  f"{2 + 3}"            -> '5'
  f"{nombre.upper()}"   -> 'ANA'
  f"{edad * 2}"         -> '60'

- Formato de números:
  f"{3.14159:.2f}"      -> '3.14'     (2 decimales)
  f"{1000000:,}"        -> '1,000,000' (separador de miles)
  f"{0.75:.0%}"         -> '75%'      (porcentaje)
  f"{255:b}"            -> '11111111' (binario)
  f"{255:x}"            -> 'ff'       (hexadecimal)
  f"{42:05d}"           -> '00042'    (relleno con ceros)

- Alineamiento:
  f"{'hola':<10}"       -> 'hola      ' (izquierda, ancho 10)
  f"{'hola':>10}"       -> '      hola' (derecha)
  f"{'hola':^10}"       -> '   hola   ' (centrado)
  f"{'hola':*^10}"      -> '***hola***' (centrado con relleno *)

- Debug (Python 3.8+):
  x = 10
  f"{x=}"               -> 'x=10'     (muestra nombre y valor)

10. CARACTERES DE ESCAPE
\\n   -> salto de línea
\\t   -> tabulación
\\\\   -> backslash literal
\\'   -> comilla simple dentro de '...'
\\"   -> comilla doble dentro de "..."

11. STRINGS MULTILINEA
texto = \"\"\"Línea 1
Línea 2
Línea 3\"\"\"
- Conservan saltos de línea tal cual.
- Se usan mucho para docstrings de funciones y módulos.

12. RAW STRINGS (cadenas crudas)
r"C:\\nueva\\carpeta"  -> el \\n NO se interpreta como salto
- Útiles para rutas de Windows y expresiones regulares.

13. CONVERSIÓN
str(42)              -> "42"
int("42")            -> 42
float("3.14")        -> 3.14
list("abc")          -> ['a','b','c']
tuple("abc")         -> ('a','b','c')

14. RECORRIDO
for c in "python":
    print(c)         -> imprime cada carácter en una línea

for i, c in enumerate("python"):
    print(i, c)      -> índice y carácter
"""


