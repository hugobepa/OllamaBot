# C:\OllamaBot\test_navegacion_minimo.py
"""Prueba del sistema de navegación"""

def menu_principal():
    print("\n" + "="*40)
    print("MENÚ PRINCIPAL")
    print("1. Chat de prueba")
    print("2. Salir")
    print("="*40)

def chat_prueba():
    print("\n--- CHAT DE PRUEBA ---")
    print("Escribe '/menu' para volver")
    print("Escribe '/exit' para salir")

    while True:
        cmd = input("> ").strip()
        if cmd == '/menu':
            print("🔄 Volviendo al menú...")
            return  # Esto vuelve al menú principal
        elif cmd == '/exit':
            print("👋 Adiós")
            exit(0)
        else:
            print(f"Escribiste: {cmd}")

# Bucle principal
while True:
    menu_principal()
    opcion = input("Opción: ")

    if opcion == "1":
        chat_prueba()  # Cuando hace return, vuelve aquí
    elif opcion == "2":
        print("👋 Hasta luego")
        break
