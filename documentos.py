# C:\OllamaBot\documentos.py
"""
Módulo para leer y procesar documentos PDF, MD, TXT
Soporta: PDF (nativo + OCR), Markdown, TXT, DOCX
"""

import ollama
from pathlib import Path
from typing import Union, List, Optional

# Intentar importar pdfplumber (recomendado) o PyPDF2
PyPDF2 = None

try:
    import pdfplumber
    PDF_ENGINE = "pdfplumber"
except ImportError:
    try:
        import PyPDF2  # type: ignore
        PDF_ENGINE = "pypdf2"
    except ImportError:
        PDF_ENGINE = None
        print("⚠️ ADVERTENCIA: Ni pdfplumber ni PyPDF2 instalados")
        print("   Ejecuta: pip install pdfplumber")

PDF2IMAGE_AVAILABLE = False

from config import MODELS, DOC_EXTS, MAX_CONTEXT, get_resultado_path
from output_handlers import OutputHandler

class DocumentProcessor:
    """Procesador de documentos PDF, MD, TXT"""

    def __init__(self):
        self.model = MODELS["documents"]  # qwen3:8b
        self.reasoning_model = MODELS["reasoning"]  # deepseek-r1

    def read_file(self, file_path: str) -> str:
        """Lee un archivo y extrae su texto según el tipo."""
        path = Path(file_path)
        ext = path.suffix.lower()

        if ext == '.pdf':
            return self._read_pdf(str(path))
        elif ext in ['.md', '.txt']:
            return self._read_text(str(path))
        elif ext == '.docx':
            return self._read_docx(str(path))
        else:
            raise ValueError(f"Formato no soportado: {ext}")

    def _read_pdf(self, pdf_path: str) -> str:
        """Lee PDF usando pdfplumber (mejor) o PyPDF2 (fallback)."""
        text = ""

        # Método 1: pdfplumber (mejor para tablas y formato)
        if PDF_ENGINE == "pdfplumber":
            try:
                with pdfplumber.open(pdf_path) as pdf:
                    for i, page in enumerate(pdf.pages):
                        page_text = page.extract_text()
                        if page_text and page_text.strip():
                            text += f"\n--- Página {i+1} ---\n{page_text}\n"
                        else:
                            # Si no hay texto, intentar OCR
                            if PDF2IMAGE_AVAILABLE:
                                text += self._ocr_pdf_page(pdf_path, i)
                if text.strip():
                    return text.strip()
            except (OSError, ValueError, RuntimeError, TypeError) as e:
                print(f"⚠️ Error con pdfplumber: {e}")
                text = ""

        # Método 2: PyPDF2 (fallback)
        if PDF_ENGINE == "pypdf2" or not text:
            try:
                with open(pdf_path, 'rb') as f:
                    if PyPDF2 is None:
                        raise ImportError("PyPDF2 no disponible")
                    reader = PyPDF2.PdfReader(f)
                    for i, page in enumerate(reader.pages):
                        page_text = page.extract_text()
                        if page_text and page_text.strip():
                            text += f"\n--- Página {i+1} ---\n{page_text}\n"
                        else:
                            if PDF2IMAGE_AVAILABLE:
                                text += self._ocr_pdf_page(pdf_path, i)
                if text.strip():
                    return text.strip()
            except (OSError, ValueError, RuntimeError, TypeError, ImportError) as e:
                print(f"⚠️ Error con PyPDF2: {e}")

        # Si todo falla y hay OCR disponible, intentar OCR a todo el PDF
        if not text.strip() and PDF2IMAGE_AVAILABLE:
            print("🔄 PDF sin texto nativo, aplicando OCR a todo el PDF...")
            text = self._ocr_full_pdf(pdf_path)

        return text if text.strip() else "[PDF vacío o no se pudo leer]"

    def _ocr_pdf_page(self, pdf_path: str, page_num: int) -> str:
        """OCR no disponible sin pytesseract. Retorna mensaje informativo."""
        return f"\n[Página {page_num+1}: OCR deshabilitado (tesseract removido)]\n"

    def _ocr_full_pdf(self, pdf_path: str) -> str:
        """OCR completo no disponible sin pytesseract. Retorna mensaje informativo."""
        return "\n[OCR completo deshabilitado: tesseract removido del proyecto]\n"

    def _read_text(self, text_path: str) -> str:
        """Lee archivo de texto plano o markdown."""
        try:
            with open(text_path, 'r', encoding='utf-8') as f:
                return f.read()
        except UnicodeDecodeError:
            # Intentar con otra codificación
            try:
                with open(text_path, 'r', encoding='latin-1') as f:
                    return f.read()
            except (OSError, ValueError, UnicodeDecodeError):
                return f"❌ No se pudo leer el archivo: {text_path}"

    def _read_docx(self, docx_path: str) -> str:
        """Lee documento Word (requiere python-docx)."""
        try:
            from docx import Document
            doc = Document(docx_path)
            text = "\n".join([para.text for para in doc.paragraphs])
            return text if text.strip() else "[Documento Word vacío]"
        except ImportError:
            return "❌ python-docx no instalado. Instalar con: pip install python-docx"

    def read_folder(self, folder_path: str) -> dict:
        """Lee todos los documentos soportados en una carpeta."""
        folder = Path(folder_path)
        contents = {}

        if not folder.is_dir():
            return {"error": f"Carpeta no encontrada: {folder_path}"}

        print(f"\n📂 Leyendo carpeta: {folder_path}")

        for ext in DOC_EXTS:
            for file in folder.glob(f"*{ext}"):
                try:
                    print(f"  📄 Leyendo: {file.name}")
                    contents[str(file)] = self.read_file(str(file))
                except (OSError, ValueError, RuntimeError, TypeError) as e:
                    contents[str(file)] = f"Error: {e}"

        if not contents:
            print("  ⚠️ No se encontraron documentos soportados")

        return contents

    def query(self,
              sources: Union[str, List[str]],
              prompt: str,
              save: bool = False,
              output_path: Optional[str] = None,
              output_format: str = 'md') -> str:
        """
        Realiza una pregunta sobre uno o varios documentos.

        Args:
            sources: Ruta de archivo, carpeta o lista de rutas
            prompt: Pregunta o instrucción sobre el/los documentos
            save: Guardar respuesta en archivo
            output_path: Ruta de salida
            output_format: 'md' o 'json'

        Returns:
            Respuesta del modelo
        """
        # Cargar documentos
        if isinstance(sources, str):
            if Path(sources).is_dir():
                documents = self.read_folder(sources)
            else:
                documents = {sources: self.read_file(sources)}
        else:
            documents = {}
            for src in sources:
                try:
                    documents[src] = self.read_file(src)
                except (OSError, ValueError, RuntimeError, TypeError) as e:
                    documents[src] = f"Error: {e}"

        # Verificar qué se cargó
        print(f"📄 Documentos cargados: {len(documents)}")
        for path, doc_content in documents.items():
            name = Path(path).name
            char_count = len(doc_content) if not doc_content.startswith("Error") else 0
            print(f"  - {name}: {char_count} caracteres")

        if not documents:
            return "❌ No se encontraron documentos válidos para procesar."

        # Construir contexto (limitar para VRAM)
        context_parts = []
        total_chars = 0
        max_chars = MAX_CONTEXT * 4  # Aprox 4 chars por token

        for name, content in documents.items():
            if total_chars + len(content) > max_chars:
                context_parts.append(
                    f"Archivo: {Path(name).name}\n"
                    "[CONTENIDO TRUNCADO POR LÍMITE DE VRAM - "
                    f"{len(content)} caracteres totales]"
                )
                break
            # Limitar cada documento individualmente
            limited_content = content[:10000] if len(content) > 10000 else content
            if len(content) > 10000:
                limited_content += "\n[CONTENIDO TRUNCADO A 10000 caracteres]"
            context_parts.append(f"Archivo: {Path(name).name}\n{limited_content}")
            total_chars += len(limited_content)

        context = "\n\n---\n\n".join(context_parts)

        # Determinar modelo según tipo de prompt
        prompt_lower = prompt.lower()
        if "refactor" in prompt_lower or "debug" in prompt_lower or "código" in prompt_lower or "codigo" in prompt_lower:
            model_to_use = MODELS["chat"]  # qwen2.5-coder:7b
        else:
            model_to_use = self.model  # qwen3:8b

        full_prompt = (
            "Basándote ÚNICAMENTE en los siguientes documentos:\n\n"
            f"{context}\n\n"
            f"INSTRUCCIÓN: {prompt}\n\n"
            "Responde de manera clara, concisa y estructurada en español.\n"
            "Si la respuesta no está en los documentos, di exactamente: "
            '"No se encuentra información en los documentos proporcionados."'
        )

        print(f"🤖 Consultando modelo {model_to_use}...")

        try:
            response = ollama.generate(
                model=model_to_use,
                prompt=full_prompt,
                options={
                    "num_ctx": MAX_CONTEXT,
                    "temperature": 0.3
                }
            )
            answer = response['response']
        except (OSError, ValueError, RuntimeError, TypeError, KeyError) as e:
            return (
                f"❌ Error al consultar Ollama: {e}\n"
                f"Verifica que modelo esté descargado: ollama pull {model_to_use}"
            )

        # Guardar resultado
        if save and output_path:
            metadata = {
                "title": "Consulta de documentos",
                "prompt": prompt,
                "documentos_analizados": [Path(p).name for p in documents],
                "modelo_usado": model_to_use,
                "total_documentos": len(documents)
            }

            if output_format == 'json':
                data = {
                    "prompt": prompt,
                    "respuesta": answer,
                    "documentos": list(documents.keys()),
                    "metadata": metadata
                }
                OutputHandler.save_json(data, output_path)
            elif output_format == 'txt':
                content = f"Pregunta: {prompt}\n\nRespuesta:\n{answer}"
                saved_txt, saved_md = OutputHandler.save_text_and_markdown(
                    content,
                    output_path,
                    metadata
                )
                print(f"💾 Respuesta guardada en: {saved_txt}")
                print(f"💾 Respuesta guardada en: {saved_md}")
            else:
                content = f"## Pregunta\n\n{prompt}\n\n## Respuesta\n\n{answer}"
                OutputHandler.save_markdown(content, output_path, metadata)

            if output_format != 'txt':
                print(f"💾 Respuesta guardada en: {output_path}")

        return answer

    # ========== MÉTODOS INTERACTIVOS CON NAVEGACIÓN ==========

    def interactive_single(self):
        """Modo interactivo para un documento con opción de volver"""
        print("\n" + "="*60)
        print("📄 PROCESAR UN DOCUMENTO")
        print("="*60)
        print("📌 COMANDOS:")
        print("   /menu  - 🔄 VOLVER AL MENÚ PRINCIPAL")
        print("   /exit  - Salir del programa")
        print("-"*60)

        while True:
            path = input("\n📎 Ruta del documento: ").strip()

            if path.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return

            if path.lower() == '/exit':
                print("👋 ¡Hasta luego!")
                exit(0)

            if not Path(path).exists():
                print(f"❌ Archivo no encontrado: {path}")
                continue

            prompt = input("❓ Pregunta sobre el documento: ").strip()

            # Commands work even in prompt input
            if prompt.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return
            if prompt.lower() == '/exit':
                print("👋 ¡Hasta luego!")
                exit(0)

            save = input("💾 ¿Guardar resultado? (s/n): ").lower() == 's'
            output_path = None
            output_format = 'txt'
            if save:
                output_path = str(get_resultado_path("documento"))

            result = self.query(path, prompt, save, output_path, output_format)
            print(f"\n📄 Respuesta:\n{result}")

            cont = input("\n🔹 Presiona Enter para continuar o escribe /menu para volver...").strip()
            if cont.lower() == '/menu':
                return

    def interactive_folder(self):
        """Modo interactivo para carpeta con opción de volver"""
        print("\n" + "="*60)
        print("📚 PROCESAR CARPETA DE DOCUMENTOS")
        print("="*60)
        print("📌 COMANDOS:")
        print("   /menu  - 🔄 VOLVER AL MENÚ PRINCIPAL")
        print("   /exit  - Salir del programa")
        print("-"*60)

        while True:
            folder = input("\n📁 Ruta de la carpeta: ").strip()

            if folder.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return

            if folder.lower() == '/exit':
                print("👋 ¡Hasta luego!")
                exit(0)

            if not Path(folder).is_dir():
                print(f"❌ Carpeta no encontrada: {folder}")
                continue

            prompt = input("❓ Pregunta sobre los documentos: ").strip()

            # Commands work even in prompt input
            if prompt.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return
            if prompt.lower() == '/exit':
                print("👋 ¡Hasta luego!")
                exit(0)

            save = input("💾 ¿Guardar resultado? (s/n): ").lower() == 's'
            output_path = None
            output_format = 'txt'
            if save:
                output_path = str(get_resultado_path("documentos"))

            result = self.query(folder, prompt, save, output_path, output_format)
            print(f"\n📚 Respuesta:\n{result}")

            cont = input("\n🔹 Presiona Enter para continuar o escribe /menu para volver...").strip()
            if cont.lower() == '/menu':
                return


# EJEMPLOS DE USO DIRECTO (para pruebas)
if __name__ == "__main__":
    processor = DocumentProcessor()

    print("\n" + "="*60)
    print("📄 PROBANDO DocumentProcessor")
    print("="*60)

    # Probar lectura de un archivo de texto
    test_file = Path("C:/OllamaBot/config.py")
    if test_file.exists():
        print(f"\n✅ Leyendo archivo de prueba: {test_file.name}")
        file_content = processor.read_file(str(test_file))
        print(f"   Contenido: {len(file_content)} caracteres")
        print(f"   Preview: {file_content[:200]}...")
    else:
        print(f"\n⚠️ Archivo de prueba no encontrado: {test_file}")

    print("\n✅ Módulo DocumentProcessor cargado correctamente")
    print("\n📌 Para usar:")
    print("   processor = DocumentProcessor()")
    print('   resultado = processor.query("ruta.pdf", "Resume este documento")')
