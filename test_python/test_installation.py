# C:\OllamaBot\test_installation.py
import sys
import subprocess

print("🔍 Verificando instalación...")
print("-" * 40)

# 1. Verificar Python
print(f"✅ Python: {sys.version}")

# 2. Verificar paquetes
packages = ["ollama", "PIL", "pytesseract"]
for pkg in packages:
    try:
        __import__(pkg.lower() if pkg != "PIL" else "PIL")
        print(f"✅ {pkg}")
    except ImportError:
        print(f"❌ {pkg} NO INSTALADO")

# 3. Verificar Ollama
try:
    result = subprocess.run(["ollama", "list"], capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ Ollama está funcionando")
        print("\n📦 Modelos instalados:")
        print(result.stdout)
    else:
        print("❌ Ollama no responde. Ejecuta: ollama serve")
except FileNotFoundError:
    print("❌ Ollama no está en el PATH")

print("-" * 40)
print("🎉 Instalación verificada!")
