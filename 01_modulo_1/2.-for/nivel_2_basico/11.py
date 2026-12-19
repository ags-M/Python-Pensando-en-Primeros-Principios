# ============================================================
#  EJERCICIO 11 - BUCLE FOR | NOVA 🤖
#  Nivel: 🟡 ITERACIÓN SOBRE COLECCIONES
# ============================================================
# ENUNCIADO:
# Dada la lista ["manzana", "banana", "cereza"], imprimir cada fruta.
# ============================================================

frutas = ["manzana", "banana", "cereza"] #? las listas van con CORCHETES

for fruta in frutas: #! en el bucle for el iterador lo llamamos fruta, el ira recorriendo la lista [ ]
    print(fruta) #* imprime una a una las frutas de la lista
    
#--------------------------------------------
print("-" * 50)
#--------------------------------------------

# ============================================================
# ENUNCIADO:
# Dada la lista ["manzana", "banana", "cereza"], calcula cuantas frutas contiene.
# ============================================================

frutas = ["manzana", "banana", "cereza"]
contador = 0
for fruta in frutas:
    contador += 1
print(contador) #* poner el print fuera del bucle, así da como resultado el valor unico de TRES, 
                #* SI estuviera adentro del bucle for daria como resultado 1, 2, 3
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
# ============================================================
# ENUNCIADO:
# Dada la lista ["manzana", "banana", "cereza"],solo imprime la fruta que comience con la letra C.
# ============================================================               
#? En Python, los textos (llamados strings) tienen herramientas integradas. 
#? La que buscás se llama .startswith() (que en inglés significa "empieza con").

frutas = ["manzana", "banana", "cereza", "Ciruela", "caquis", "Castañas"]

for fruta in frutas:
    if fruta.lower().startswith("c"):
    # Le preguntamos a Python: ¿SI esta fruta empieza con "c"? imprimela
        print(f"Encontré una fruta que empieza con C: {fruta}")

"""
🧩 Explicación con tus 4 Fases del Pensamiento Computacional:

Descomposición: Tenemos que recorrer la lista (ya lo hacés con el for) 
y evaluar cada elemento individualmente.

Reconocimiento de patrones: Usamos la misma estructura for fruta in frutas:. 
El patrón no cambia, solo le agregamos un filtro.

Abstracción: Lo único que nos importa de la palabra fruta en este momento es 
su primera letra. Ignoramos el resto.

Diseño de algoritmos: Usamos fruta.startswith("c"). Python mira la primera 
letra de la variable fruta. Si es "c", devuelve True (Verdadero) y 
el if se activa. Si es "m" o "b", devuelve False (Falso) y salta el print.

__________________________________________________________________________

🩺 Analogía con la Clínica Médica:

Imaginate que tenés una lista de signos o síntomas en una historia clínica

"""
#--------------------------------------------
print("-" * 50)
#--------------------------------------------
signos = ["taquicardia", "bradicardia", "cianosis", "hipotermia"]

for signo in signos:
    if signo.startswith("b"):
        print(f"Alerta: El signo empieza con B -> {signo}")

#? Resultado en pantalla: Alerta: El signo empieza con B -> bradicardia.
#! ¡Acabás de FILTRAR datos clínicos con un bucle y un if! 🏥
#--------------------------------------------
print("-" * 50)
#--------------------------------------------