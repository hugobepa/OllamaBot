# C:\OllamaBot\test_fase2_corregido.py
"""Script de prueba para Fase 2 - Versión corregida"""

import sys
from pathlib import Path

# Añadir directorio actual al path
sys.path.insert(0, str(Path(__file__).parent))

print("🧪 TESTING FASE 2 - OLLAMA BOT (CORREGIDO)")
print("="*50)

# 1. Verificar paquetes instalados
packages = {
    "PyPDF2": "PyPDF2",
    "pdfplumber": "pdfplumber",
    "pdf2image": "pdf2image",
    "PIL": "PIL",
    "pytesseract": "pytesseract"
}

print("\n📦 Verificando paquetes:")
for name, module in packages.items():
    try:
        __import__(module)
        print(f"  ✅ {name}")
    except ImportError as e:
        print(f"  ❌ {name} - Instalar con: pip install {module.lower()}")

# 2. Probar importaciones de nuestros módulos
print("\n📁 Importando módulos propios:")
try:
    from config import MODELS, OUTPUT_DIR
    print("  ✅ config.py")

    from chat_simple import SimpleChat
    print("  ✅ chat_simple.py")

    from ocr_fotos import OCRFoto
    print("  ✅ ocr_fotos.py")

    from documentos import DocumentProcessor
    print("  ✅ documentos.py (versión corregida)")

    from drag_drop import DragDropHandler
    print("  ✅ drag_drop.py")

    from output_handlers import OutputHandler
    print("  ✅ output_handlers.py")

except Exception as e:
    print(f"  ❌ Error: {e}")

# 3. Verificar modelos en Ollama
print("\n🔍 Verificando modelos Ollama:")
import subprocess
try:
    result = subprocess.run(["ollama", "list"], capture_output=True, text=True)
    if result.returncode == 0:
        for task, model in MODELS.items():
            if model in result.stdout:
                print(f"  ✅ {task}: {model}")
            else:
                print(f"  ⚠️ {task}: {model} (no descargado - ejecuta: ollama pull {model})")
    else:
        print("  ❌ Ollama no responde. Ejecuta: ollama serve")
except FileNotFoundError:
    print("  ❌ Ollama no está en el PATH")

# 4. Crear archivo de prueba simple
print("\n📝 Creando archivo de prueba...")
test_file = Path("C:/OllamaBot/prueba.txt")
with open(test_file, 'w', encoding='utf-8') as f:
    f.write("Este es un archivo de prueba para verificar la lectura de documentos.\n")
    f.write("El sistema Ollama Bot debe poder leer este texto correctamente.")

print(f"  ✅ Archivo creado: {test_file}")

print("\n" + "="*50)
print("🎉 VERIFICACIÓN COMPLETADA!")
print("\n📌 Para iniciar el sistema:")
print("   cd C:\\OllamaBot")
print("   python main.py")
print("\n📌 Para probar solo el procesador de documentos:")
print("   python documentos.py")
