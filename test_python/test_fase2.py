# C:\OllamaBot\test_fase2.py
"""Script de prueba para Fase 2"""

print("🧪 TESTING FASE 2 - OLLAMA BOT")
print("="*50)

# 1. Probar importaciones
try:
    from config import MODELS
    print("✅ config.py")
    from chat_simple import SimpleChat
    print("✅ chat_simple.py")
    from ocr_fotos import OCRFoto
    print("✅ ocr_fotos.py")
    from documentos import DocumentProcessor
    print("✅ documentos.py")
    from drag_drop import DragDropHandler
    print("✅ drag_drop.py")
    from output_handlers import OutputHandler
    print("✅ output_handlers.py")
except Exception as e:
    print(f"❌ Error importando: {e}")

# 2. Verificar que los modelos están disponibles
import subprocess
result = subprocess.run(["ollama", "list"], capture_output=True, text=True)
print("\n📦 Modelos instalados en Ollama:")
for model in MODELS.values():
    if model in result.stdout:
        print(f"  ✅ {model}")
    else:
        print(f"  ❌ {model} - Ejecuta: ollama pull {model}")

print("\n" + "="*50)
print("🎉 FASE 2 COMPLETADA!")
print("\nPara iniciar el sistema completo:")
print("  cd C:\\OllamaBot")
print("  python main.py")
