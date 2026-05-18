# C:\OllamaBot\config.py
 
from pathlib import Path

# Rutas
BASE_DIR = Path("C:/OllamaBot")
OUTPUT_DIR = BASE_DIR / "outputs"
TEMP_DIR = BASE_DIR / "temp"
DOCS_DIR = Path("C:/Users/User/Documents/programacion2025/ollama")

# Crear directorios
for dir_path in [BASE_DIR, OUTPUT_DIR, TEMP_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Modelos asignados (OPTIMIZADO PARA 6GB VRAM)
# Cargar todos causa crash por VRAM insuficiente (9.9GB > 6GB)
# qwen3:8b SOLO cargar bajo demanda para documentos pesados
MODELS = {
    "chat": "qwen2.5-coder:7b",                             # ~4.7GB - Chat + programación
    "reasoning": "MFDoom/deepseek-r1-tool-calling:8b",      # ~4.9GB - Razonamiento complejo
    "ocr": "ibm/granite3.3-vision:2b",                      # ~3.6GB - OCR (estable, vision)
    "vision": "ibm/granite3.3-vision:2b",                   # ~3.6GB - Visión ligera
    # Documents - cargar bajo demanda (qwen3:8b = 5.2GB, muy pesado para VRAM)
    "documents": "qwen3:8b"
}

# Extensiones soportadas
IMAGE_EXTS = {'.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.webp'}
DOC_EXTS = {'.pdf', '.md', '.txt', '.docx'}

# Configuración de contexto
MAX_CONTEXT = 8192  # tokens

# Directorio de resultados (junto a los scripts)
RESULTADOS_DIR = BASE_DIR / "resultados"
RESULTADOS_DIR.mkdir(parents=True, exist_ok=True)


def get_resultado_path(prefix: str) -> Path:
    """
    Devuelve la siguiente ruta disponible para guardar un resultado.
    Formato: C:/OllamaBot/resultados/{prefix}-resultado-{n}.txt
    donde n es el número consecutivo empezando en 0.

    Args:
        prefix: nombre de la opción (ej: 'chat-simple', 'imagen', 'web')
    """
    n = 0
    while True:
        candidate = RESULTADOS_DIR / f"{prefix}-resultado-{n}.txt"
        if not candidate.exists():
            return candidate
        n += 1
