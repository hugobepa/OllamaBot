# C:\OllamaBot\output_handlers.py
"""
Módulo para guardar resultados en diferentes formatos: .md, .json, .txt
(Para PDF se necesita reportlab - se mostrará advertencia si no está instalado)
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional

class OutputHandler:
    """Manejador unificado de formatos de salida"""

    @staticmethod
    def save_markdown(content: str, path: str, metadata: Optional[Dict] = None) -> str:
        """
        Guarda contenido en formato Markdown.

        Args:
            content: Texto a guardar
            path: Ruta del archivo (.md)
            metadata: Diccionario con metadatos (título, fuente, etc.)
        """
        path = Path(path)

        # Validar que no sea un directorio
        if path.is_dir():
            raise ValueError(f"Debes especificar un archivo, no un directorio: {path}")

        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, 'w', encoding='utf-8') as f:
            # Título
            if metadata and metadata.get('title'):
                f.write(f"# {metadata['title']}\n\n")
            else:
                f.write(f"# Resultado - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

            # Metadatos
            if metadata:
                f.write("## 📋 Información\n\n")
                for key, value in metadata.items():
                    if key != 'title':
                        f.write(f"- **{key}:** {value}\n")
                f.write("\n---\n\n")

            # Contenido principal
            f.write(content)

            # Pie de página
            f.write(f"\n\n---\n*Generado el {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")

        return str(path)

    @staticmethod
    def save_json(data: Dict[str, Any], path: str) -> str:
        """
        Guarda datos en formato JSON.

        Args:
            data: Diccionario con datos
            path: Ruta del archivo (.json)
        """
        path = Path(path)

        # Validar que no sea un directorio
        if path.is_dir():
            raise ValueError(f"Debes especificar un archivo, no un directorio: {path}")

        path.parent.mkdir(parents=True, exist_ok=True)

        # Añadir timestamp automático
        if 'timestamp' not in data:
            data['timestamp'] = datetime.now().isoformat()

        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        return str(path)

    @staticmethod
    def save_text(content: str, path: str) -> str:
        """
        Guarda texto plano.

        Args:
            content: Texto a guardar
            path: Ruta del archivo (.txt)
        """
        path = Path(path)

        # Validar que no sea un directorio
        if path.is_dir():
            raise ValueError(f"Debes especificar un archivo, no un directorio: {path}")

        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)

        return str(path)

    @staticmethod
    def save_text_and_markdown(content: str,
                               txt_path: str,
                               metadata: Optional[Dict] = None) -> tuple[str, str]:
        """Guarda contenido en .txt y .md con el mismo nombre base."""
        txt = Path(txt_path)
        if txt.suffix.lower() != '.txt':
            txt = txt.with_suffix('.txt')
        md = txt.with_suffix('.md')

        saved_txt = OutputHandler.save_text(content, str(txt))
        saved_md = OutputHandler.save_markdown(content, str(md), metadata)
        return saved_txt, saved_md

    @staticmethod
    def save_pdf(content: str, path: str, title: str = "Documento"):
        """
        Guarda contenido en PDF.
        NOTA: Requiere reportlab. Si no está instalado, guarda como .txt y muestra advertencia.
        """
        path = Path(path)

        # Validar que no sea un directorio
        if path.is_dir():
            raise ValueError(f"Debes especificar un archivo, no un directorio: {path}")

        path.parent.mkdir(parents=True, exist_ok=True)

        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.enums import TA_JUSTIFY

            doc = SimpleDocTemplate(str(path), pagesize=letter)
            styles = getSampleStyleSheet()

            # Estilo personalizado
            style_normal = ParagraphStyle(
                'Normal',
                parent=styles['Normal'],
                alignment=TA_JUSTIFY,
                fontSize=10,
                leading=14
            )

            # Construir contenido
            story = []
            story.append(Paragraph(title, styles['Title']))
            story.append(Spacer(1, 12))

            # Dividir por líneas y crear párrafos
            for line in content.split('\n'):
                if line.strip():
                    story.append(Paragraph(line, style_normal))
                    story.append(Spacer(1, 6))

            doc.build(story)
            return str(path)

        except ImportError:
            # Fallback: guardar como .txt
            txt_path = path.with_suffix('.txt')
            OutputHandler.save_text(content, txt_path)
            print(f"⚠️ reportlab no instalado. Guardado como TXT: {txt_path}")
            return str(txt_path)
