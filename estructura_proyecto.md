<!-- markdownlint-disable -->
# ESTRUCTURA DEL PROYECTO OLLAMA BOT

## Resumen General

**OllamaBot** = Sistema chatbot en Python para Windows 11 con Ollama (LLM local).

- **VRAM**: 6GB (optimizado)
- **Python**: 3.15
- **Funciones**: Chat, OCR de imágenes, procesamiento de documentos (PDF/MD/TXT), drag & drop
- **Modelos**: qwen2.5-coder, deepseek-r1, Nanonets-OCR-s, LightOnOCR-2, granite3.3-vision, qwen3

```
C:\OllamaBot\
├── main.py                 # 🚀 ENTRY POINT - Menú principal
├── config.py               # ⚙️ Configuración global y constantes
├── chat_simple.py          # 💬 Chat sin archivos (modelo chat)
├── ocr_fotos.py            # 🖼️ OCR de imágenes (Tesseract + Vision Ollama)
├── documentos.py           # 📄 Procesamiento PDF/MD/TXT/DOCX
├── drag_drop.py            # 🖱️ Handler arrastrar archivos
├── output_handlers.py      # 📤 Guardado de resultados
├── arrastrar_aqui.bat      # 🖥️ Launcher batch
├── prueba.txt              # 🧪 Tests varios
├── errores.md              # 📋 Registro de errores
├── pendientes_26052026.md  # 📝 Pendientes
├── manual_uso.md           # 📖 Manual de usuario
├── comando_base.md         # 📋 Comandos base
├── prompt_config_install...# 📋 Prompt original del proyecto
├── outputs/                # 📁 Resultados guardados
└── temp/                   # 📁 Archivos temporales
```

---

## Análisis por Archivo

### 1. [main.py](main.py) — Entry Point

**Propósito**: Menú principal unificado que orchrestra todos los módulos.

**Funciones**:
| Método | Descripción |
|--------|-------------|
| `show_menu()` | Muestra opciones 1-8 + 0 |
| `run()` | Loop principal, routing de opciones |
| `clear_screen()` | Limpia terminal |
| `json_for_image_menu()` | Genera JSON para editar imagen |

**Flujo**:

```
┌─────────────────────────────────────┐
│           MENÚ PRINCIPAL            │
├────┬────────────────────────────────┤
│ 1  │ Chat simple                    │
│ 2  │ OCR - Una imagen               │
│ 3  │ OCR - Múltiples (carpeta)      │
│ 4  │ Documento - Un archivo         │
│ 5  │ Documento - Carpeta completa   │
│ 6  │ Drag & Drop                    │
│ 7  │ Generar JSON editar imagen     │
│ 8  │ Configuración                  │
│ 0  │ Salir                          │
└────┴────────────────────────────────┘
           ↓
    Instancia cada módulo
           ↓
    .interactive() → modo interactivo
```

---

### 2. [config.py](config.py) — Configuración Global

**Constantes clave**:

| Variable      | Valor                              | Uso                   |
| ------------- | ---------------------------------- | --------------------- |
| `OUTPUT_DIR`  | `C:/OllamaBot/outputs`             | Guardar resultados    |
| `TEMP_DIR`    | `C:/OllamaBot/temp`                | Archivos temporales   |
| `DOCS_DIR`    | `C:/Users/.../ollama`              | Carpeta documentos    |
| `MAX_CONTEXT` | `8192`                             | Tokens máximo         |
| `IMAGE_EXTS`  | `{'.png', '.jpg', ...}`            | Extensiones imagen    |
| `DOC_EXTS`    | `{'.pdf', '.md', '.txt', '.docx'}` | Extensiones documento |

**Modelos Ollama asignados**:

| Clave          | Modelo                            | VRAM   | Uso                           |
| -------------- | --------------------------------- | ------ | ----------------------------- |
| `chat`         | `qwen2.5-coder:7b`                | ~5.2GB | Chat general                  |
| `reasoning`    | `deepseek-r1-tool-calling:8b`     | ~5.8GB | Razonamiento complejo         |
| `ocr_high`     | `yasserrmd/Nanonets-OCR-s:latest` | ~5-6GB | OCR calidad                   |
| `ocr_fast`     | `maternion/LightOnOCR-2:1b`       | ~0.8GB | OCR rápido                    |
| `vision_light` | `ibm/granite3.3-vision:2b`        | ~1.5GB | Visión ligera                 |
| `documents`    | `qwen3:8b`                        | ~6GB   | Resúmenes docs (cuidado VRAM) |

---

### 3. [chat_simple.py](chat_simple.py) — Chat Sin Archivos

**Clase**: `SimpleChat`

**Métodos**:
| Método | Descripción |
|--------|-------------|
| `send(prompt, save, output_path)` | Envía prompt, guarda si `save=True` |
| `_save_output(prompt, answer, path)` | Guarda conversación en `.md` |
| `clear()` | Limpia historial |
| `interactive()` | Modo interactivo con `/menu` |

**Historial**: Mantiene últimos 20 mensajes, limita a 10 si exede (por VRAM).

**Salida guardada**:

```markdown
# Conversación con Ollama

**Modelo:** qwen2.5-coder:7b
**Fecha:** 2026-05-16

## Prompt del usuario

[texto]

## Respuesta del asistente

[respuesta]
```

---

### 4. [ocr_fotos.py](ocr_fotos.py) — OCR de Imágenes

**Clase**: `OCRFoto`

**Motores OCR**:

| Motor             | Método                    | Velocidad | Calidad |
| ----------------- | ------------------------- | --------- | ------- |
| **Tesseract**     | `extract_pytesseract()`   | Rápido    | Media   |
| **Ollama Vision** | `extract_ollama_vision()` | Lento     | Alta    |

**Modelos Vision**:

- `ocr_high` (Nanonets) = calidad máxima
- `ocr_fast` (LightOn) = velocidad
- `vision_light` (Granite) = uso ligero

**Métodos**:

| Método                                     | Descripción               |
| ------------------------------------------ | ------------------------- |
| `extract_pytesseract(image_path, lang)`    | OCR local (spa+eng)       |
| `extract_ollama_vision(image_path, fast)`  | OCR con Ollama            |
| `process_single(image_path, prompt, save)` | Procesa una imagen        |
| `process_folder(folder_path, save)`        | Procesa carpeta completa  |
| `interactive_single()`                     | Modo interactivo 1 imagen |
| `interactive_folder()`                     | Modo interactivo carpeta  |

---

### 5. [documentos.py](documentos.py) — Procesamiento Documentos

**Clase**: `DocumentProcessor`

**Formatos soportados**: PDF, MD, TXT, DOCX

**Motores PDF**:

| Motor        | Ventaja                             |
| ------------ | ----------------------------------- |
| `pdfplumber` | Mejor para tablas/formato           |
| `PyPDF2`     | Fallback si pdfplumber no instalado |

** Métodos principales**:

| Método                           | Descripción                  |
| -------------------------------- | ---------------------------- |
| `read_file(file_path)`           | Lee según extensión          |
| `_read_pdf(pdf_path)`            | Extrae texto + OCR páginas   |
| `_read_text(file_path)`          | Lee MD/TXT                   |
| `_read_docx(file_path)`          | Lee DOCX                     |
| `query(file_path, prompt, save)` | Pregunta sobre doc           |
| `summarize(file_path, save)`     | Resume doc                   |
| `interactive_single()`           | 1 documento interactivo      |
| `interactive_folder()`           | Carpeta completa interactivo |

---

### 6. [drag_drop.py](drag_drop.py) — Drag & Drop Handler

**Clase**: `DragDropHandler`

**Propósito**: Procesa archivos arrastrados al terminal.

**Flujo**:

```
Archivo detectado → Extensión → Módulo apropiado
     ↓
  .jpg/.png → ocr_fotos.py
  .pdf/.md → documentos.py
  otro → ⚠️ no soportado
```

**Métodos**:

| Método                              | Descripción            |
| ----------------------------------- | ---------------------- |
| `process_files(file_paths, prompt)` | Procesa lista archivos |
| `interactive_drag_drop()`           | Modo interactivo       |

---

### 7. [output_handlers.py](output_handlers.py) — Manejo de Salida

_(No visto, se infiere función)_

Módulo para guardar resultados en:

- `.md` (Markdown)
- `.txt` (Texto plano)
- `.json` (Datos estructurados)

---

### 8. [arrastrar_aqui.bat](arrastrar_aqui.bat) — Launcher

Batch para ejecutar la aplicación:

```batch
@echo off
python C:\OllamaBot\main.py
pause
```

---

## Modelo de Datos / Comunicación

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   main.py    │────▶│   chat_simple │     │  ocr_fotos  │
│  (Orquestador)│     │     .py      │     │    .py      │
└──────────────┘     └──────────────┘     └──────────────┘
       │                    │                    │
       ▼                    ▼                    ▼
  input usuario        ollama.chat()        ollama.generate()
                                     + pytesseract
       │                    │                    │
       ▼                    ▼                    ▼
  OUTPUT_DIR/           OUTPUT_DIR/           OUTPUT_DIR/
  outputs/              outputs/              outputs/
```

---

## Paquetes Python Clave

| Paquete       | Uso                        |
| ------------- | -------------------------- |
| `ollama`      | Cliente LLM local          |
| `pytesseract` | OCR local (Tesseract)      |
| `PIL/Pillow`  | Manejo de imágenes         |
| `pdfplumber`  | Extracción PDF avanzada    |
| `pdf2image`   | PDF → imagenes para OCR    |
| `streamlit`   | (instalado, no usado aún?) |

---

## Comandos del Sistema

| Comando | Función                  |
| ------- | ------------------------ |
| `/menu` | Volver al menú principal |
| `/exit` | Salir del programa       |

---

## Próximos Pasos (pendientes)

- Mejorar manejo de errores
- Soporte para más formatos
- Interfaz web (streamlit?)
- YouTube summarizer (en prompt original)
- JSON para retocar imágenes

---

## Links

- [Repo Ollama](https://ollama.com/)
- [Modelos disponibles](https://ollama.com/library)
- [Prompt original del proyecto](prompt_config_install_ollama_chat-ocr.md)

