"""
LIBRERÍAS DE ANÁLISIS DE DATOS (LIBRERÍA ESTÁNDAR)
==================================================

1. math
   - math.sqrt(x)        -> raíz cuadrada
   - math.pow(x, y)      -> x elevado a y
   - math.ceil(x)        -> redondeo hacia arriba
   - math.floor(x)       -> redondeo hacia abajo
   - math.pi, math.e     -> constantes

2. statistics
   - statistics.mean(t)     -> promedio
   - statistics.median(t)   -> mediana
   - statistics.mode(t)     -> moda
   - statistics.stdev(t)    -> desviación estándar muestral
   - statistics.pstdev(t)   -> desviación estándar poblacional
   - statistics.variance(t) -> varianza

3. random
   - random.randint(a, b)    -> entero aleatorio entre a y b
   - random.uniform(a, b)    -> float aleatorio entre a y b
   - random.choice(tupla)    -> un elemento al azar
   - random.sample(tupla, k) -> k elementos sin repetir
   - random.shuffle(lista)   -> mezcla in-place (necesita lista)
   - random.seed(n)          -> fija la semilla (reproducible)

4. collections
   - Counter(tupla)           -> cuenta frecuencias
   - namedtuple("Nombre", "campo1 campo2") -> tupla con campos nombrados
   - defaultdict(tipo)        -> diccionario con valor por defecto

5. itertools
   - itertools.combinations(t, k)  -> combinaciones de k elementos
   - itertools.permutations(t, k)  -> permutaciones de k elementos
   - itertools.product(t1, t2)     -> producto cartesiano
   - itertools.chain(t1, t2)       -> concatena iterables
   - itertools.groupby(t, key)     -> agrupa por clave

6. datetime
   - datetime.date(año, mes, día)
   - datetime.datetime.now()
   - datetime.timedelta(días=7)
"""

