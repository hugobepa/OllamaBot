# C:\OllamaBot\drag_drop.py
"""
Módulo para manejar archivos arrastrados a la aplicación.
Soporta:
- Imágenes (OCR automático)
- Documentos (resumen/preguntas)
- Múltiples archivos a la vez
"""

import sys
import os
from pathlib import Path
from typing import List

from ocr_fotos import OCRFoto
from documentos import DocumentProcessor
from config import IMAGE_EXTS, DOC_EXTS, OUTPUT_DIR
from output_handlers import OutputHandler

class DragDropHandler:
    """Manejador de archivos por drag & drop"""

    def __init__(self):
        self.ocr = OCRFoto(use_ollama=True)
        self.doc_processor = DocumentProcessor()

    def process_files(self, file_paths: List[str], prompt: str = None) -> dict:
        """
        Procesa archivos arrastrados según su tipo.

        Args:
            file_paths: Lista de rutas de archivos
            prompt: Pregunta opcional para aplicar a todos

        Returns:
            Diccionario con resultados por archivo
        """
        results = {}

        for file_path in file_paths:
            path = Path(file_path)
            ext = path.suffix.lower()

            print(f"\n📄 Procesando: {path.name}")

            if ext in IMAGE_EXTS:
                # Procesar como imagen
                text = self.ocr.process_single(
                    str(path),
                    prompt=prompt,
                    save=False
                )
                results[str(path)] = text

            elif ext in DOC_EXTS:
                # Procesar como documento
                if prompt:
                    text = self.doc_processor.query(
                        str(path),
                        prompt=prompt,
                        save=False
                    )
                else:
                    text = self.doc_processor.read_file(str(path))
                results[str(path)] = text

            else:
                results[str(path)] = f"⚠️ Formato no soportado: {ext}"

        return results

    def interactive_drag_drop(self):
        """Modo interactivo esperando archivos arrastrados CON OPCIÓN DE VOLVER"""
        print("\n" + "="*60)
        print("🖱️ MODO DRAG & DROP - Ollama Bot")
        print("="*60)
        print("\n📌 INSTRUCCIONES:")
        print("1. Arrastra archivos o carpetas a esta ventana")
        print("2. Presiona Enter después de pegar las rutas")
        print("3. Escribe '/menu' para volver al menú principal")
        print("4. Escribe '/exit' para salir")
        print("-"*60)

        while True:
            print("\n📎 Arrastra archivos aquí:")
            user_input = input("> ").strip()

            if user_input.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return

            if user_input.lower() == '/exit':
                print("👋 ¡Hasta luego!")
                exit(0)

            # Limpiar comillas y espacios
            paths = user_input.replace('"', '').split()

            # Expandir carpetas a archivos
            all_files = []
            for p in paths:
                path = Path(p)
                if path.is_dir():
                    # Buscar archivos soportados en carpeta
                    for ext in IMAGE_EXTS | DOC_EXTS:
                        all_files.extend(path.glob(f"*{ext}"))
                elif path.is_file():
                    all_files.append(path)

            if not all_files:
                print("❌ No se encontraron archivos válidos")
                continue

            print(f"\n✅ Archivos encontrados: {len(all_files)}")
            for f in all_files:
                print(f"  - {f.name}")

            # Preguntar si quiere aplicar un prompt a todos
            apply_prompt = input("\n❓ ¿Aplicar una pregunta a todos los archivos? (s/n): ").lower()
            prompt = None
            if apply_prompt == 's':
                prompt = input("❓ Pregunta/Instrucción: ")

            # Procesar
            print("\n🔄 Procesando...")
            results = self.process_files([str(f) for f in all_files], prompt)

            # Mostrar resultados
            print("\n" + "="*60)
            print("📊 RESULTADOS:")
            print("="*60)

            for file_path, content in results.items():
                name = Path(file_path).name
                preview = content[:300] + "..." if len(content) > 300 else content
                print(f"\n📄 {name}:\n{'-'*40}\n{preview}\n{'-'*40}")

            # Preguntar si guardar
            save_all = input("\n💾 ¿Guardar todos los resultados? (s/n): ").lower()
            if save_all == 's':
                output_dir = input("📁 Directorio de salida (Enter para default): ").strip()
                if not output_dir:
                    output_dir = "C:/OllamaBot/outputs"
                output_dir = Path(output_dir)
                output_dir.mkdir(parents=True, exist_ok=True)

                for file_path, content in results.items():
                    name = Path(file_path).stem
                    output_path = output_dir / f"{name}_resultado.txt"
                    metadata = {
                        "title": f"Resultado de: {Path(file_path).name}",
                        "archivo_original": str(Path(file_path).name)
                    }
                    saved_txt, saved_md = OutputHandler.save_text_and_markdown(
                        content,
                        str(output_path),
                        metadata
                    )
                    print(f"💾 Guardado: {saved_txt}")
                    print(f"💾 Guardado: {saved_md}")

    @staticmethod
    def create_batch_file():
        """Crea un archivo .bat para arrastrar archivos directamente."""
        bat_content = '''@echo off
title Ollama Bot - Drag & Drop
echo ========================================
echo   OLLAMA BOT - Arrastra archivos aqui
echo ========================================
echo.
echo Instrucciones:
echo 1. Arrastra archivos a esta ventana
echo 2. Presiona Enter
echo 3. Espera el procesamiento
echo.
set /p files="Archivos: "
python "C:\\OllamaBot\\drag_drop.py" %files%
pause
'''
        bat_path = Path("C:/OllamaBot/arrastrar_aqui.bat")
        with open(bat_path, 'w', encoding='utf-8') as f:
            f.write(bat_content)
        print(f"✅ Archivo batch creado: {bat_path}")
        print("   Ahora puedes arrastrar archivos directamente a 'arrastrar_aqui.bat'")


# EJECUCIÓN DIRECTA
if __name__ == "__main__":
    # Si se pasan argumentos (archivos arrastrados al .bat)
    if len(sys.argv) > 1:
        handler = DragDropHandler()
        files = sys.argv[1:]
        results = handler.process_files(files)

        print("\n📊 RESULTADOS:")
        for path, content in results.items():
            print(f"\n--- {Path(path).name} ---")
            print(content[:500])
    else:
        # Modo interactivo
        handler = DragDropHandler()
        handler.interactive_drag_drop()
