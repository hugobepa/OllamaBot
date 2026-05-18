# C:\OllamaBot\main.py
"""
SISTEMA UNIFICADO OLLAMA BOT
Menú principal que integra todas las funciones CON NAVEGACIÓN COMPLETA
"""

import sys
import os
import json
from pathlib import Path
from datetime import datetime

# Añadir directorio actual al path
sys.path.insert(0, str(Path(__file__).parent))

from chat_simple import SimpleChat
from ocr_fotos import OCRFoto
from documentos import DocumentProcessor
from drag_drop import DragDropHandler
from scraping import WebScraper
from config import OUTPUT_DIR, DOCS_DIR

# Directorio raíz del proyecto (donde están los scripts)
BASE_DIR = Path(__file__).parent

class OllamaBot:
    def __init__(self):
        self.chat = SimpleChat()
        self.ocr = OCRFoto(use_ollama=True)
        self.doc_processor = DocumentProcessor()
        self.drag_drop = DragDropHandler()
        self.scraper = WebScraper()

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_menu(self):
        self.clear_screen()
        print("\n" + "="*60)
        print("🤖 OLLAMA BOT - Sistema Unificado v1.0")
        print("="*60)
        print("📊 VRAM: 6GB optimizado | Modelos: 4 activos")
        print("-"*60)
        print("1. 💬 Chat simple (sin archivos)")
        print("2. 🖼️ OCR - Una imagen")
        print("3. 📸 OCR - Múltiples imágenes (carpeta)")
        print("4. 📄 Documento - Un archivo (PDF/MD/TXT)")
        print("5. 📚 Documento - Carpeta completa")
        print("6. 🖱️ Drag & Drop - Arrastrar archivos")
        print("7. 🗂️ Generar JSON para editar imagen")
        print("8. ⚙️ Configuración")
        print("9. 🌐 Web Scraping - Resumir URL")
        print("0. ❌ Salir")
        print("-"*60)
        print("💡 En cualquier submenú escribe '/menu' para volver aquí")
        print("="*60)

    def run(self):
        while True:
            self.show_menu()
            choice = input("\n📌 Selecciona una opción: ").strip()

            if choice == "1":
                self.chat.interactive()  # Ahora tiene /menu

            elif choice == "2":
                self.ocr.interactive_single()  # Método con /menu

            elif choice == "3":
                self.ocr.interactive_folder()  # Método con /menu

            elif choice == "4":
                self.doc_processor.interactive_single()  # Método con /menu

            elif choice == "5":
                self.doc_processor.interactive_folder()  # Método con /menu

            elif choice == "6":
                self.drag_drop.interactive_drag_drop()  # Método con /menu

            elif choice == "7":
                self.json_for_image_menu()  # Nuevo método

            elif choice == "8":
                self.show_config()
                input("\n🔹 Presiona Enter para continuar...")

            elif choice == "9":
                self.scraper.interactive_scrape()

            elif choice == "0":
                print("\n👋 ¡Hasta luego!")
                break

            else:
                print("❌ Opción inválida")
                input("\n🔹 Presiona Enter para continuar...")

    def json_for_image_menu(self):
        """Extrae información de una imagen y guarda el resultado como JSON"""
        import ollama as _ollama
        import base64 as _base64

        print("\n" + "="*60)
        print("🗂️ EXTRAER INFORMACIÓN DE IMAGEN → JSON")
        print("="*60)
        print("📌 COMANDOS:")
        print("   /menu  - 🔄 VOLVER AL MENÚ PRINCIPAL")
        print("   /exit  - Salir del programa")
        print("-"*60)

        while True:
            img_path = input("\n📎 Ruta de la imagen: ").strip()

            if img_path.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return
            if img_path.lower() == '/exit':
                print("👋 ¡Hasta luego!")
                exit(0)
            if not Path(img_path).exists():
                print(f"❌ Imagen no encontrada: {img_path}")
                continue

            # Preguntar qué extraer
            print("\n¿Qué quieres extraer de la imagen?")
            print("  1. 📝 Texto de la foto (OCR)")
            print("  2. 🔍 Descripción de elementos de la foto")
            print("  3. 📝+🔍 Ambos (texto + descripción)")
            tipo = input("\nEscoge opción (1/2/3): ").strip()
            if tipo not in ("1", "2", "3"):
                print("❌ Opción no válida, elige 1, 2 o 3")
                continue

            # Pregunta personalizada opcional
            extra = input(
                "❓ ¿Alguna pregunta adicional sobre la imagen? "
                "(Enter para omitir): "
            ).strip()

            # Leer imagen en base64
            try:
                with open(img_path, "rb") as f:
                    img_b64 = _base64.b64encode(f.read()).decode()
            except OSError as e:
                print(f"❌ No se pudo leer la imagen: {e}")
                continue

            from config import MODELS
            modelo_vision = MODELS.get("vision_light", MODELS.get("ocr", ""))

            resultado = {}
            resultado["imagen"] = img_path
            resultado["fecha"] = datetime.now().isoformat()

            # --- Extracción de texto ---
            if tipo in ("1", "3"):
                print("\n⏳ Extrayendo texto (OCR)...")
                try:
                    resp_ocr = _ollama.generate(
                        model=modelo_vision,
                        prompt=(
                            "Extrae TODO el texto visible en esta imagen exactamente "
                            "como aparece, manteniendo saltos de línea y estructura. "
                            "Si no hay texto responde: [Sin texto visible]"
                        ),
                        images=[img_b64],
                        options={"num_ctx": 4096}
                    )
                    texto = str(getattr(resp_ocr, "response", resp_ocr)).strip()
                except (OSError, ValueError, RuntimeError, AttributeError) as e:
                    texto = f"Error al extraer texto: {e}"
                resultado["texto_extraido"] = texto
                print("\n📝 TEXTO EXTRAÍDO:")
                print("-" * 50)
                print(texto)
                print("-" * 50)

            # --- Descripción de elementos ---
            if tipo in ("2", "3"):
                print("\n⏳ Analizando elementos de la imagen...")
                try:
                    resp_desc = _ollama.generate(
                        model=modelo_vision,
                        prompt=(
                            "Describe detalladamente los elementos visuales de esta imagen: "
                            "objetos, personas, colores, formas, posiciones relativas y contexto general. "
                            "Sé preciso y organizado."
                        ),
                        images=[img_b64],
                        options={"num_ctx": 4096}
                    )
                    descripcion = str(getattr(resp_desc, "response", resp_desc)).strip()
                except (OSError, ValueError, RuntimeError, AttributeError) as e:
                    descripcion = f"Error al describir: {e}"
                resultado["descripcion_elementos"] = descripcion
                print("\n🔍 DESCRIPCIÓN DE ELEMENTOS:")
                print("-" * 50)
                print(descripcion)
                print("-" * 50)

            # --- Pregunta adicional ---
            if extra:
                print(f"\n⏳ Procesando tu pregunta: {extra}")
                ctx_text = resultado.get("texto_extraido", "")
                ctx_desc = resultado.get("descripcion_elementos", "")
                try:
                    resp_extra = _ollama.generate(
                        model=MODELS.get("chat", modelo_vision),
                        prompt=(
                            "Analiza la siguiente información extraída de una imagen y "
                            "responde la pregunta del usuario.\n\n"
                            f"Texto OCR:\n{ctx_text}\n\n"
                            f"Descripción visual:\n{ctx_desc}\n\n"
                            f"Pregunta: {extra}"
                        ),
                        options={"num_ctx": 4096}
                    )
                    resp_extra_txt = str(getattr(resp_extra, "response", resp_extra)).strip()
                except (OSError, ValueError, RuntimeError, AttributeError) as e:
                    resp_extra_txt = f"Error al procesar pregunta: {e}"
                resultado["pregunta_adicional"] = extra
                resultado["respuesta_adicional"] = resp_extra_txt
                print("\n💬 RESPUESTA A TU PREGUNTA:")
                print("-" * 50)
                print(resp_extra_txt)
                print("-" * 50)

            # --- Guardar JSON en la carpeta 'resultados' ---
            carpeta_resultados = Path("resultados")
            carpeta_resultados.mkdir(parents=True, exist_ok=True)  # Crear carpeta si no existe

            json_str = json.dumps(resultado, indent=4)
            # Verificar que json_str esté definido y no sea None
            if not json_str:
                print("\n⚠️ Error: No se generó un JSON válido para guardar.")
                continue

            saved_path = None
            for ext in (".json", ".txt"):
                try:
                    out_file = carpeta_resultados / f"json-resultado{ext}"
                    out_file.write_text(json_str, encoding="utf-8")
                    saved_path = out_file
                    break
                except OSError:
                    continue

            if saved_path:
                print(f"\n✅ Guardado en: {saved_path}")
            else:
                print("\n⚠️ No se pudo guardar el archivo.")

            continuar = input(
                "\n🔹 Presiona Enter para procesar otra imagen "
                "o escribe /menu para volver: "
            ).strip()
            if continuar.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return

    def show_config(self):
        print("\n⚙️ CONFIGURACIÓN ACTUAL")
        print("="*40)
        print("📁 Directorio base: C:\\OllamaBot")
        print(f"💾 Directorio salidas: {OUTPUT_DIR}")
        print(f"📂 Documentos por defecto: {DOCS_DIR}")
        print("\n📦 Modelos asignados:")
        from config import MODELS
        for task, model in MODELS.items():
            print(f"   - {task}: {model}")
        print("\n💡 Comandos disponibles:")
        print("   /menu - Volver al menú principal (en cualquier submenú)")
        print("   /exit - Salir del programa")
        print("   /save - Guardar conversación (en chat)")
        print("   /clear - Limpiar historial (en chat)")


if __name__ == "__main__":
    # Crear directorios necesarios
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    Path("C:/OllamaBot/temp").mkdir(parents=True, exist_ok=True)

    # Crear archivo batch para drag & drop si no existe
    batch_file = Path("C:/OllamaBot/arrastrar_aqui.bat")
    if not batch_file.exists():
        DragDropHandler.create_batch_file()

    # Iniciar bot
    bot = OllamaBot()
    bot.run()
