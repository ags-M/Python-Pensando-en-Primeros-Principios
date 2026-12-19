# ============================================================
#  EJERCICIO 33 - BUCLE FOR | NOVA 🤖
#  Nivel: 🔴 BREAK, CONTINUE Y CASOS ESPECIALES
# ============================================================
# ENUNCIADO:
# Pedir contraseñas al usuario hasta que ingrese "python123" (máximo 3 intentos).
# ============================================================

contraseña_correcta = "python123"

for intento in range(3):
    contraseña = input("Ingresa la contraseña: ").lower()
    
    if contraseña == contraseña_correcta:
        print("✓ Acceso concedido")
        break  # ← Sale del bucle inmediatamente
    else:
        print(f"✗ Contraseña incorrecta (intento {intento + 1}/3)")

else:
    # ← Este else se ejecuta si el bucle termina SIN usar break
    print("⚠ Bloqueado: superaste los 3 intentos")