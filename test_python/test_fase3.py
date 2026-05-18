# C:\OllamaBot\test_fase3.py
"""Verificación completa del sistema"""

import subprocess
import sys
from pathlib import Path

print("🔍 VERIFICACIÓN FINAL - OLLAMA BOT v1.0")
print("=" * 50)

# Verificar todo el sistema
checks = []

# 1. Verificar Ollama
try:
    result = subprocess.run(['ollama', 'list'], capture_output=True, text=True)
    ollama_ok = result.returncode == 0
    checks.append(("Ollama corriendo", ollama_ok))
except FileNotFoundError:
    checks.append(("Ollama corriendo", False))

# 2. Verificar modelos descargados
try:
    result = subprocess.run(['ollama', 'list'], capture_output=True, text=True)
    models_output = result.stdout
    models = ['qwen2.5-coder', 'Nanonets-OCR', 'LightOnOCR']
    models_ok = any(m in models_output for m in models)
    checks.append(("Modelos descargados", models_ok))
except:
    checks.append(("Modelos descargados", False))

# 3. Verificar paquetes Python
packages = ['ollama', 'pytesseract', 'PIL', 'PyPDF2']
packages_ok = True
for pkg in packages:
    try:
        __import__(pkg if pkg != 'PIL' else 'PIL')
    except ImportError:
        packages_ok = False
        break
checks.append(("Paquetes Python", packages_ok))

# 4. Verificar directorio outputs
outputs_dir = Path('C:/OllamaBot/outputs')
checks.append(("Directorio outputs", outputs_dir.exists()))

# 5. Verificar archivo batch drag&drop
batch_file = Path('C:/OllamaBot/arrastrar_aqui.bat')
checks.append(("Archivo batch drag&drop", batch_file.exists()))

# Mostrar resultados
for name, result in checks:
    status = "✅" if result else "❌"
    print(f"{status} {name}")

print("\n" + "=" * 50)

# Mostrar mensajes adicionales
if all(result for _, result in checks):
    print("🎉 ¡SISTEMA COMPLETO Y LISTO PARA USAR!")
    print("\n📌 Para iniciar:")
    print("   cd C:\\OllamaBot")
    print("   python main.py")
else:
    print("⚠️ Algunas verificaciones fallaron. Ejecuta:")
    print("\n   # Instalar paquetes faltantes:")
    print("   pip install ollama pytesseract pdf2image PyPDF2 pillow")
    print("\n   # Descargar modelos:")
    print("   ollama pull qwen2.5-coder:7b")
    print("   ollama pull yasserrmd/Nanonets-OCR-s:latest")
    print("\n   # Crear directorios:")
    print("   mkdir C:\\OllamaBot\\outputs")

print("\n📖 Manual completo: C:\\OllamaBot\\manual_uso.md")
