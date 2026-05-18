# C:\OllamaBot\ocr_fotos.py
"""
Módulo para extraer texto de imágenes usando:
- Modelos vision de Ollama (mayor calidad)
"""

import ollama  # type: ignore
import json
from PIL import Image
from pathlib import Path
from typing import Any, Optional
import base64

from config import MODELS, IMAGE_EXTS, get_resultado_path
from output_handlers import OutputHandler  # type: ignore

class OCRFoto:
    """Procesador de OCR para imágenes y fotos"""

    def __init__(self, use_ollama: bool = True):
        """
        Args:
            use_ollama: True = usar modelo vision de Ollama (calidad),
                       False = usar fallback básico
        """
        self.use_ollama = use_ollama
        self.model_ocr = MODELS["ocr"]  # Nanonets-OCR-s

    @staticmethod
    def _get_response_text(response: Any) -> str:
        """Extrae texto de respuesta de Ollama en formatos dict/objeto."""
        if isinstance(response, dict):
            value = response.get("response", "")
            return str(value).strip()

        value = getattr(response, "response", "")
        if value:
            return str(value).strip()

        return str(response).strip()

    @staticmethod
    def _is_line_request(prompt: str) -> bool:
        """Detecta si usuario pide listar líneas del OCR."""
        p = prompt.lower()
        triggers = ["linea", "lineas", "línea", "líneas", "muestrame", "muestrame las"]
        return any(t in p for t in triggers)

    @staticmethod
    def _format_numbered_lines(text: str) -> str:
        """Convierte texto OCR en líneas numeradas y limpias."""
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        if not lines:
            return "No se encontraron líneas con texto en OCR."
        return "\n".join([f"{idx}. {line}" for idx, line in enumerate(lines, 1)])

    def extract_ollama_vision(self, image_path: str) -> str:
        """
        Extrae texto usando modelo vision de Ollama (mejor calidad).

        Args:
            image_path: Ruta de la imagen
        """
        try:
            # Convertir imagen a base64
            with open(image_path, 'rb') as img_file:
                img_base64 = base64.b64encode(img_file.read()).decode()

            response = ollama.generate(
                model=self.model_ocr,
                prompt="""Extrae TODO el texto visible en esta imagen.
                - Mantén el formato original (saltos de línea, números)
                - Si hay tablas, mantén la estructura
                - Si no hay texto, responde: "[No se encontró texto en la imagen]"
                - Devuelve SOLO el texto, sin explicaciones adicionales""",
                images=[img_base64],
                options={"num_ctx": 4096}
            )

            text = self._get_response_text(response)
            return text if text else "[No se encontró texto en la imagen]"

        except (OSError, KeyError, TypeError, ValueError) as e:
            return f"❌ Error en OCR con Ollama: {e}"

    def process_single(self,
                       image_path: str,
                       prompt: Optional[str] = None,
                       save: bool = False,
                       output_path: Optional[str] = None,
                       output_format: str = 'md') -> str:
        """
        Procesa una imagen individual.

        Args:
            image_path: Ruta de la imagen
            prompt: Pregunta adicional sobre la imagen (opcional)
            save: Guardar resultado en archivo
            output_path: Ruta de salida
            output_format: 'md', 'json', 'txt'

        Returns:
            Texto extraído o respuesta a la pregunta
        """
        image_file = Path(image_path)

        if not image_file.exists():
            return f"❌ Archivo no encontrado: {image_file}"

        print(f"🖼️ Procesando: {image_file.name}")

        # Extraer texto con Ollama Vision
        extracted_text = self.extract_ollama_vision(str(image_file))

        # Mostrar en terminal
        print(f"\n📝 TEXTO EXTRAÍDO:\n{'-'*40}\n{extracted_text}\n{'-'*40}")

        # Si hay prompt adicional, procesar
        if prompt:
            print(f"🤔 Procesando pregunta: {prompt}")
            # Atajo: cuando piden líneas, responder directo sin LLM.
            if self._is_line_request(prompt):
                result = self._format_numbered_lines(extracted_text)
            else:
                full_prompt = (
                    "Tienes OCR ya extraído de una imagen. "
                    "NO digas que no puedes ver imágenes. "
                    "Responde solo con base en el texto OCR.\n\n"
                    f"Texto OCR:\n{extracted_text}\n\n"
                    f"Pregunta usuario: {prompt}\n\n"
                    "Si falta información, dilo claramente usando el texto OCR disponible."
                )

                response = ollama.generate(
                    model=MODELS["chat"],
                    prompt=full_prompt,
                    options={"num_ctx": 4096}
                )
                result = self._get_response_text(response)
            print(f"\n💬 RESPUESTA:\n{result}")
        else:
            result = extracted_text

        # Guardar si se solicita
        if save and output_path:
            metadata = {
                "title": f"OCR - {image_file.name}",
                "imagen_original": str(image_file),
                "metodo": "Ollama Vision"
            }

            if output_format == 'json':
                data = {
                    "imagen": str(image_file),
                    "texto_extraido": extracted_text,
                    "pregunta": prompt,
                    "respuesta": result if prompt else None,
                    "metadata": metadata
                }
                OutputHandler.save_json(data, output_path)
            elif output_format == 'txt':
                saved_txt, saved_md = OutputHandler.save_text_and_markdown(
                    result if prompt else extracted_text,
                    output_path,
                    metadata
                )
                print(f"💾 Guardado en: {saved_txt}")
                print(f"💾 Guardado en: {saved_md}")
            else:
                content = result if prompt else extracted_text
                OutputHandler.save_markdown(content, output_path, metadata)

            if output_format != 'txt':
                print(f"💾 Guardado en: {output_path}")

        return result

    def process_folder(self,
                       folder_path: str,
                       prompt: Optional[str] = None,
                       save: bool = False,
                       output_path: Optional[str] = None,
                       output_format: str = 'md') -> dict:
        """
        Procesa todas las imágenes en una carpeta.

        Returns:
            Diccionario {nombre_archivo: texto_extraido}
        """
        folder = Path(folder_path)

        if not folder.is_dir():
            return {"error": f"Carpeta no encontrada: {folder_path}"}

        results = {}
        print(f"\n📂 Procesando carpeta: {folder_path}")

        for img_path in folder.iterdir():
            if img_path.suffix.lower() in IMAGE_EXTS:
                print(f"\n--- Procesando: {img_path.name} ---")
                text = self.process_single(
                    str(img_path),
                    prompt=prompt,
                    save=False  # Guardamos todo junto al final
                )
                results[img_path.name] = text

        # Guardar resultados consolidados
        if save and output_path:
            if output_format == 'json':
                OutputHandler.save_json(results, output_path)
            elif output_format == 'txt':
                combined_text = "\n\n---\n\n".join(
                    [f"{name}:\n{text}" for name, text in results.items()]
                )
                metadata = {
                    "title": f"OCR Batch - {folder.name}",
                    "total_imagenes": len(results)
                }
                saved_txt, saved_md = OutputHandler.save_text_and_markdown(
                    combined_text,
                    output_path,
                    metadata
                )
                print(f"💾 Resultados consolidados guardados en: {saved_txt}")
                print(f"💾 Resultados consolidados guardados en: {saved_md}")
            else:
                content = "\n\n---\n\n".join(
                    [f"## {name}\n\n{text}" for name, text in results.items()]
                )
                metadata = {
                    "title": f"OCR Batch - {folder.name}",
                    "total_imagenes": len(results)
                }
                OutputHandler.save_markdown(content, output_path, metadata)

            if output_format != 'txt':
                print(f"💾 Resultados consolidados guardados en: {output_path}")

        print(f"\n✅ Procesadas {len(results)} imágenes")
        return results

    def to_json_for_editing(self, image_path: str, output_path: str) -> dict:
        """
        Genera un archivo JSON con metadata de la imagen para edición posterior.

        Args:
            image_path: Ruta de la imagen original
            output_path: Ruta del JSON de salida
        """
        image = Image.open(image_path)

        # Extraer texto con Ollama Vision
        text = self.extract_ollama_vision(image_path)

        # Solicitar sugerencias de edición al modelo
        edit_prompt = f"""
        Analiza esta descripción de imagen y sugiere 3-5 mejoras de edición:

        Texto extraído: {text[:1000]}

        Sugiere mejoras como: brillo, contraste, recorte, rotación, filtros, etc.
        Formato: lista numerada con razón técnica.
        """

        suggestions_response = ollama.generate(
            model=MODELS["chat"],
            prompt=edit_prompt,
            options={"num_ctx": 2048}
        )

        data = {
            "original_image": str(image_path),
            "dimensions": {"width": image.width, "height": image.height},
            "format": image.format,
            "mode": image.mode,
            "ocr_text": text,
            "edit_suggestions": self._get_response_text(suggestions_response),
            "suggested_commands": [
                f"convert {image_path} -brightness-contrast 10x5 output.jpg",
                f"convert {image_path} -deskew 40% output.jpg",
                f"convert {image_path} -sharpen 0x1 output.jpg"
            ]
        }

        # Mostrar JSON en pantalla antes de guardar
        json_str = json.dumps(data, indent=2, ensure_ascii=False)
        print("\n" + "="*60)
        print("📋 JSON PARA EDITAR:")
        print("="*60)
        print(json_str)
        print("="*60 + "\n")

        OutputHandler.save_json(data, output_path)
        print(f"🗂️ JSON para edición guardado en: {output_path}")

        return data

    # ========== MÉTODOS INTERACTIVOS CON NAVEGACIÓN ==========

    def interactive_single(self):
        """Modo interactivo para procesar una imagen con opción de volver"""
        print("\n" + "="*60)
        print("🖼️ OCR - PROCESAR UNA IMAGEN")
        print("="*60)
        print("📌 COMANDOS:")
        print("   /menu  - 🔄 VOLVER AL MENÚ PRINCIPAL")
        print("   /exit  - Salir del programa")
        print("-"*60)

        while True:
            path = input("\n📎 Ruta de la imagen: ").strip()

            if path.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return

            if path.lower() == '/exit':
                print("👋 ¡Hasta luego!")
                exit(0)

            if not Path(path).exists():
                print(f"❌ Archivo no encontrado: {path}")
                continue

            prompt = input(
                "❓ Pregunta sobre la imagen (Enter para solo OCR): "
            ).strip()
            save = input("💾 ¿Guardar resultado? (s/n): ").lower() == 's'
            output_path = None
            output_format = 'txt'
            if save:
                output_path = str(get_resultado_path("imagen"))

            self.process_single(
                path, prompt if prompt else None,
                save, output_path, output_format
            )

            input(
                "\n🔹 Presiona Enter para continuar "
                "o escribe /menu para volver..."
            )

    def interactive_folder(self):
        """Modo interactivo para procesar carpeta con opción de volver"""
        print("\n" + "="*60)
        print("📸 OCR - MÚLTIPLES IMÁGENES (CARPETA)")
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

            prompt = input(
                "❓ Pregunta para todas las imágenes (opcional): "
            ).strip()
            save = input(
                "💾 ¿Guardar resultados consolidados? (s/n): "
            ).lower() == 's'
            output_path = None
            output_format = 'txt'
            if save:
                output_path = str(get_resultado_path("imagenes"))

            self.process_folder(
                folder, prompt if prompt else None,
                save, output_path, output_format
            )

            input(
                "\n🔹 Presiona Enter para continuar "
                "o escribe /menu para volver..."
            )


# EJEMPLOS DE USO DIRECTOS
if __name__ == "__main__":
    ocr = OCRFoto(use_ollama=True)

    print("\n" + "="*60)
    print("EJEMPLOS DE OCR PARA FOTOS")
    print("="*60)

    print("\n✅ Módulo OCR cargado correctamente")
    print("Para usar, descomenta los ejemplos y añade rutas reales")