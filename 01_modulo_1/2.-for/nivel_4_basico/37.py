# ============================================================
#  EJERCICIO 37 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Simular un cajero: pedir montos hasta que el usuario ingrese 0 para salir.
# ============================================================

# ============================================================
# ENUNCIADO:
# Simular un cajero: pedir montos hasta que el usuario ingrese 0 para salir.
# ============================================================

lista_monto = []
# Usamos range(1.000.000) para tener "muchas vueltas" disponibles
for i in range(1000000):
    monto = float(input("Ingresa un monto de dinero (0 para salir): "))
    if monto == 0:
        break
    
    lista_monto.append(monto)
    print(f"Montos ingresados hasta ahora: {lista_monto}")

print(f"\nTotal de movimientos: {len(lista_monto)}")
print(f"Suma total: {sum(lista_monto)}")

"""
📌 Explicación línea por línea:

lista_monto = [] → creamos una lista vacía para guardar los montos.
for i in range(100): → el bucle se ejecuta hasta 100 veces (suficiente para un cajero).
monto = float(input(...)) → pedimos un número al usuario.
if monto == 0: break → si ingresa 0, salimos del bucle.
lista_monto.append(monto) → agregamos el monto a la lista.
sum(lista_monto) → suma todos los montos guardados.

"""