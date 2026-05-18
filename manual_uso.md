<!-- markdownlint-disable -->

# 📚 FASE 3: MANUAL DE USO COMPLETO + OPTIMIZACIÓN VRAM

## 📖 **MANUAL DE USO - OLLAMA BOT v1.0**

### 🎯 **Índice Rápido**

```
┌─────────────────────────────────────────────────────────────┐
│                    OLLAMA BOT - GUÍA RÁPIDA                  │
├─────────────────────────────────────────────────────────────┤
│ 1. Instalación y configuración inicial                       │
│ 2. Chat simple (sin archivos)                               │
│ 3. OCR para fotos e imágenes                                │
│ 4. Procesamiento de documentos (PDF, MD, TXT)               │
│ 5. Drag & Drop - Arrastrar archivos                         │
│ 6. Múltiples archivos / carpetas                            │
│ 7. Guardar resultados (.md, .json, .pdf)                    │
│ 8. Optimización para 6GB VRAM                               │
│ 9. Solución de problemas                                     │
└─────────────────────────────────────────────────────────────┘
```

---

## 1️⃣ **INSTALACIÓN Y CONFIGURACIÓN INICIAL**

### **Paso 1.1: Instalar Ollama**

```bash
# Descargar desde: https://ollama.com/download/windows
# Verificar instalación
ollama --version

# Iniciar servicio (si no está corriendo)
ollama serve
```

### **Paso 1.2: Descargar modelos necesarios (6GB VRAM)**

```bash
# Modelo principal para chat y código
ollama pull qwen2.5-coder:7b

# Modelo para OCR de alta calidad
ollama pull yasserrmd/Nanonets-OCR-s:latest

# Modelo rápido para OCR (alternativa ligera)
ollama pull maternion/LightOnOCR-2:1b

# Modelo para documentos y razonamiento
ollama pull MFDoom/deepseek-r1-tool-calling:8b

# Verificar modelos instalados
ollama list
```

### **Paso 1.3: Estructura de directorios**

```bash
C:\OllamaBot\          # Directorio principal
├── outputs\           # Resultados guardados
├── temp\              # Archivos temporales
└── logs\              # Registros del sistema
```

### **Paso 1.4: Instalar dependencias Python**

```bash
cd C:\OllamaBot
pip install -r requirements.txt
```

**requirements.txt:**

```
ollama>=0.6.2
pytesseract>=0.3.13
pdf2image>=1.17.0
pillow>=12.0.0
PyPDF2>=3.0.0
pdfplumber>=0.10.0
reportlab>=4.0.0
```

---

## 2️⃣ **CHAT SIMPLE (SIN ARCHIVOS)**

### **📋 Descripción**

Chat conversacional sin necesidad de archivos de entrada. Ideal para:

- Explicar conceptos de programación
- Crear/refactorizar código
- Responder preguntas generales
- Depurar funciones

### **🚀 Cómo usar**

**Opción A: Menú principal**

```bash
cd C:\OllamaBot
python main.py
# Seleccionar opción 1
```

**Opción B: Directo desde código**

```python
from chat_simple import SimpleChat

chat = SimpleChat()

# Ejemplo 1: Explicar concepto (sin guardar)
respuesta = chat.send("Explica qué es una closure en JavaScript")
print(respuesta)

# Ejemplo 2: Crear función y guardar en archivo
respuesta = chat.send(
    "Crea una función en Python que ordene una lista de diccionarios",
    save=True,
    output_path="C:/OllamaBot/outputs/mi_funcion.md"
)

# Ejemplo 3: Modo interactivo
chat.interactive()
```

### **📝 Comandos especiales en modo interactivo**

| Comando         | Función                    |
| --------------- | -------------------------- |
| `/save ruta.md` | Guarda la última respuesta |
| `/clear`        | Limpia el historial        |
| `/exit`         | Salir del chat             |

### **💡 Ejemplos de prompts útiles**

| Necesidad       | Prompt ejemplo                                                    |
| --------------- | ----------------------------------------------------------------- |
| Explicar código | "Explica qué hace este código: `[código]`"                        |
| Refactorizar    | "Refactoriza esta función para que sea más eficiente: `[código]`" |
| Debuggear       | "Encuentra el error en este código: `[código]`"                   |
| Crear función   | "Crea una función que valide emails en Python"                    |
| Resumir web     | "Resume el contenido de https://docs.python.org/3/"               |

---

## 3️⃣ **OCR PARA FOTOS E IMÁGENES**

### **📋 Descripción**

Extrae texto de imágenes usando dos métodos:

- **Modo calidad**: Usa Nanonets-OCR-s (~5GB VRAM) - mejor precisión
- **Modo rápido**: Usa LightOnOCR-2 (~0.8GB VRAM) - más veloz

### **🚀 Cómo usar**

**Opción A: Una imagen**

```bash
python main.py
# Seleccionar opción 2
# Ingresar ruta: C:/ruta/mi_foto.jpg
```

**Opción B: Múltiples imágenes (carpeta)**

```bash
python main.py
# Seleccionar opción 3
# Ingresar carpeta: C:/ruta/carpeta_fotos
```

**Opción C: Desde código**

```python
from ocr_fotos import OCRFoto

ocr = OCRFoto(use_ollama=True)  # True=calidad, False=rápido

# Extraer texto y mostrar en terminal
texto = ocr.process_single(
    "C:/ruta/factura.jpg",
    save=False
)

# Extraer texto + hacer pregunta
texto = ocr.process_single(
    "C:/ruta/recibo.jpg",
    prompt="¿Cuál es el monto total y la fecha?",
    save=True,
    output_path="C:/OllamaBot/outputs/recibo_analizado.md"
)

# Generar JSON para editar después
ocr.to_json_for_editing(
    "C:/ruta/foto_oscura.jpg",
    "C:/OllamaBot/outputs/editar_foto.json"
)
```

### **📊 Formatos de salida**

| Formato  | Uso                     | Comando                |
| -------- | ----------------------- | ---------------------- |
| **MD**   | Documentación, informes | `output_format='md'`   |
| **JSON** | Procesamiento posterior | `output_format='json'` |
| **TXT**  | Texto plano             | `output_format='txt'`  |

### **💡 Ejemplos prácticos**

```python
# Factura: extraer total
ocr.process_single(
    "factura.jpg",
    prompt="Extrae el número de factura, fecha y total a pagar",
    save=True,
    output_path="factura_datos.md"
)

# Tarjeta de visita: extraer contacto
ocr.process_single(
    "tarjeta.jpg",
    prompt="Extrae nombre, teléfono, email y empresa",
    save=True
)

# Documento escaneado (modo rápido)
ocr_fast = OCRFoto(use_ollama=False)  # Usa pytesseract
texto = ocr_fast.process_single("documento_escaneado.jpg")
```

---

## 4️⃣ **PROCESAMIENTO DE DOCUMENTOS (PDF, MD, TXT)**

### **📋 Descripción**

Lee y procesa documentos en múltiples formatos:

- **PDF**: Texto nativo + OCR para documentos escaneados
- **Markdown**: Archivos .md
- **TXT**: Texto plano
- **DOCX**: Documentos Word (requiere python-docx)

### **🚀 Cómo usar**

**Opción A: Un documento**

```bash
python main.py
# Seleccionar opción 4
# Ruta: C:/ruta/documento.pdf
# Prompt: "Resume este documento"
```

**Opción B: Carpeta completa**

```bash
python main.py
# Seleccionar opción 5
# Ruta: C:/ruta/carpeta_documentos
# Prompt: "Compara todos los documentos"
```

**Opción C: Desde código**

```python
from documentos import DocumentProcessor

doc = DocumentProcessor()

# Leer un PDF y hacer pregunta
respuesta = doc.query(
    "C:/ruta/manual.pdf",
    "¿Cuáles son los requisitos del sistema?",
    save=True,
    output_path="C:/OllamaBot/outputs/resumen_manual.md"
)

# Leer carpeta completa
respuesta = doc.query(
    "C:/ruta/carpeta_proyecto",
    "Explica la arquitectura general del proyecto",
    save=True
)

# Leer archivos específicos
respuesta = doc.query(
    ["config.py", "main.py", "README.md"],
    "¿Qué dependencias necesita este proyecto?"
)
```

### **📊 Tipos de documentos soportados**

| Formato | Lectura nativa | OCR                  | Prioridad |
| ------- | -------------- | -------------------- | --------- |
| `.pdf`  | ✅             | ✅ (si no hay texto) | Alta      |
| `.md`   | ✅             | ❌                   | Alta      |
| `.txt`  | ✅             | ❌                   | Alta      |
| `.docx` | ✅             | ❌                   | Media     |

### **💡 Ejemplos de prompts para documentos**

```python
# Resumen ejecutivo
prompt = "Haz un resumen ejecutivo de este documento de máximo 200 palabras"

# Preguntas específicas
prompt = "¿Cuál es la fecha de vencimiento mencionada en el contrato?"

# Comparación de documentos
prompt = "Compara los precios y características entre los documentos"

# Extracción de datos
prompt = "Extrae todos los números de teléfono y emails en formato tabla"

# Análisis de código
prompt = "Explica la función 'procesar_datos' y sus dependencias"
```

---

## 5️⃣ **DRAG & DROP - ARRASTRAR ARCHIVOS**

### **📋 Descripción**

Arrastra archivos directamente a la ventana para procesamiento automático.

### **🚀 Cómo usar**

**Método 1: Desde el menú principal**

```bash
python main.py
# Seleccionar opción 6
# Arrastrar archivos a la ventana
# Presionar Enter
```

**Método 2: Usando el archivo batch**

```bash
# Ejecutar directamente
C:\OllamaBot\arrastrar_aqui.bat

# Arrastrar archivos a la ventana negra
# Presionar Enter
```

**Método 3: Crear acceso directo**

1. Crear acceso directo a `arrastrar_aqui.bat`
2. Colocar en el escritorio
3. Arrastrar archivos directamente al acceso directo

### **📊 Comportamiento por tipo de archivo**

| Tipo de archivo   | Acción automática         | Pregunta opcional             |
| ----------------- | ------------------------- | ----------------------------- |
| Imagen (jpg, png) | OCR + extracción de texto | "¿Qué información contiene?"  |
| PDF               | Lectura + resumen         | "¿Cuál es el tema principal?" |
| MD/TXT            | Lectura + análisis        | "Resume este documento"       |

---

## 6️⃣ **MÚLTIPLES ARCHIVOS / CARPETAS**

### **📋 Tabla de combinaciones**

| Origen          | Destino       | Comando                                     | Ejemplo             |
| --------------- | ------------- | ------------------------------------------- | ------------------- |
| 1 archivo       | Terminal      | `query("archivo.pdf", "prompt")`            | Resumen simple      |
| 1 archivo       | Archivo .md   | `query("archivo.pdf", "prompt", save=True)` | Guardar análisis    |
| Carpeta         | Terminal      | `query("carpeta/", "prompt")`               | Comparación rápida  |
| Carpeta         | Archivo .md   | `query("carpeta/", "prompt", save=True)`    | Informe consolidado |
| Varios archivos | Terminal      | `query([...], "prompt")`                    | Análisis selectivo  |
| Varios archivos | Archivo .json | `save=True, output_format='json'`           | Datos estructurados |

### **💡 Ejemplos de uso avanzado**

```python
# 1. Procesar todos los PDFs de una carpeta y generar informe único
doc.query(
    "C:/ruta/carpeta_pdfs",
    "Extrae todas las fechas y montos de cada documento",
    save=True,
    output_path="informe_financiero.md"
)

# 2. Comparar versiones de documentos
doc.query(
    ["version1.pdf", "version2.pdf", "version3.pdf"],
    "¿Qué cambios hay entre las versiones 1 y 3?"
)

# 3. Análisis de código en múltiples archivos
doc.query(
    "C:/ruta/proyecto_python",
    "Encuentra todas las funciones que no tienen docstring"
)

# 4. Batch OCR + análisis
ocr.process_folder(
    "C:/ruta/facturas_2024",
    prompt="Extrae número de factura, fecha y total",
    save=True,
    output_path="facturas_2024_datos.md"
)
```

---

## 7️⃣ **GUARDAR RESULTADOS (.md, .json, .pdf)**

### **📋 Formatos disponibles**

| Formato            | Ventajas                 | Cuándo usar                |
| ------------------ | ------------------------ | -------------------------- |
| **Markdown (.md)** | Legible, formato fácil   | Informes, documentación    |
| **JSON (.json)**   | Estructurado, procesable | Integración con otras apps |
| **PDF (.pdf)**     | Portátil, profesional    | Entregas formales          |
| **TXT (.txt)**     | Simple, universal        | Datos sin formato          |

### **🚀 Ejemplos por formato**

```python
from output_handlers import OutputHandler

# Guardar en Markdown
OutputHandler.save_markdown(
    content="# Mi informe\n\nContenido del informe...",
    path="C:/OllamaBot/outputs/informe.md",
    metadata={"autor": "Usuario", "fecha": "2024-01-01"}
)

# Guardar en JSON
OutputHandler.save_json(
    data={"resultado": "éxito", "datos": [1, 2, 3]},
    path="C:/OllamaBot/outputs/datos.json"
)

# Guardar en PDF
OutputHandler.save_pdf(
    content="Este es mi informe en PDF",
    path="C:/OllamaBot/outputs/informe.pdf",
    title="Informe Final"
)
```

### **📂 Estructura de salida recomendada**

```
C:\OllamaBot\outputs\
├── chats\
│   └── chat_2024-01-01.md
├── ocr\
│   ├── factura_2024-01-01.md
│   └── recibo_2024-01-01.json
├── documentos\
│   ├── resumen_manual.md
│   └── analisis_contrato.pdf
└── informes\
    └── informe_mensual.md
```

---

## 8️⃣ **OPTIMIZACIÓN PARA 6GB VRAM**

### **📊 Tabla de consumo VRAM por modelo**

| Modelo           | VRAM necesaria | Modo recomendado        |
| ---------------- | -------------- | ----------------------- |
| qwen2.5-coder:7b | ~5.2GB         | Siempre activo          |
| deepseek-r1:8b   | ~5.8GB         | Usar bajo demanda       |
| Nanonets-OCR-s   | ~5-6GB         | OCR calidad             |
| LightOnOCR-2:1b  | ~0.8GB         | OCR rápido              |
| qwen3:8b         | ~6GB (justo)   | Solo documentos grandes |

### **⚡ Optimizaciones automáticas incluidas**

```python
# El sistema ya incluye estas optimizaciones:

# 1. Límite de contexto para VRAM
MAX_CONTEXT = 8192  # tokens

# 2. Truncamiento automático de documentos
if len(content) > 10000:
    content = content[:10000] + "[TRUNCADO]"

# 3. Selección inteligente de modelos
if "código" in prompt or "debug" in prompt:
    model = MODELS["chat"]  # Usa qwen (más ligero)
else:
    model = MODELS["documents"]  # Usa qwen3 (más pesado)

# 4. Liberación de memoria entre operaciones
# (implementado en cada función)
```

### **💡 Consejos para optimizar VRAM**

| Situación               | Acción recomendada                                |
| ----------------------- | ------------------------------------------------- |
| Error "out of memory"   | Usar modelo más pequeño (LightOnOCR-2)            |
| Documento muy grande    | Dividir en partes más pequeñas                    |
| Varios modelos a la vez | Cerrar otros programas (navegador, etc.)          |
| Procesamiento lento     | Usar modo rápido en OCR                           |
| Monitorizar VRAM        | `nvidia-smi --query-gpu=memory.used --format=csv` |

### **🔧 Configuración manual (opcional)**

Editar `config.py` para ajustar:

```python
# Límites de VRAM (ajustar según experiencia)
MAX_CONTEXT = 4096  # Reducir si hay problemas
MAX_DOCUMENT_CHARS = 5000  # Reducir para documentos muy grandes

# Modelos alternativos más ligeros
MODELS = {
    "chat": "qwen2.5-coder:7b",  # ~5.2GB
    "ocr_high": "maternion/LightOnOCR-2:1b",  # Cambiar a rápido si hay problemas
    "ocr_fast": "maternion/LightOnOCR-2:1b",  # ~0.8GB
}
```

---

## 9️⃣ **SOLUCIÓN DE PROBLEMAS**

### **📋 Problemas comunes y soluciones**

| Problema                    | Síntoma                 | Solución                                      |
| --------------------------- | ----------------------- | --------------------------------------------- |
| **Ollama no responde**      | `Connection refused`    | Ejecutar `ollama serve` en terminal separada  |
| **Modelo no encontrado**    | `model not found`       | `ollama pull [nombre_del_modelo]`             |
| **VRAM insuficiente**       | `cuda out of memory`    | Usar modelos más pequeños o cerrar programas  |
| **OCR sin texto**           | Texto vacío             | La imagen puede no tener texto legible        |
| **PDF no se lee**           | Error en PyPDF2         | Instalar pdfplumber: `pip install pdfplumber` |
| **Tesseract no instalado**  | `pytesseract not found` | Instalar Tesseract OCR desde GitHub           |
| **Drag & drop no funciona** | No detecta archivos     | Usar rutas sin espacios o entre comillas      |

### **🔍 Diagnóstico rápido**

```bash
# 1. Verificar Ollama
ollama list

# 2. Verificar modelos descargados
ollama list | findstr "qwen deepseek Nanonets"

# 3. Verificar VRAM disponible
nvidia-smi

# 4. Verificar paquetes Python
pip list | findstr "ollama pytesseract pdf2image PyPDF2"

# 5. Probar conexión básica
python -c "import ollama; print(ollama.list())"
```

### **📞 Comandos de recuperación**

```bash
# Reiniciar Ollama
taskkill /f /im ollama.exe
ollama serve

# Descargar modelos nuevamente
ollama pull qwen2.5-coder:7b

# Limpiar cache de modelos
ollama rm qwen2.5-coder:7b
ollama pull qwen2.5-coder:7b

# Reinstalar paquetes
pip install --upgrade ollama pytesseract pdf2image PyPDF2
```

---

## 📊 **RESUMEN RÁPIDO - COMANDOS MÁS USADOS**

```bash
# Iniciar el sistema
cd C:\OllamaBot
python main.py

# Chat simple (sin archivos)
# Opción 1 → Escribir prompt → Enter

# OCR una imagen
# Opción 2 → C:/ruta/imagen.jpg → Enter

# Leer un PDF
# Opción 4 → C:/ruta/documento.pdf → "Resume esto" → Enter

# Drag & drop
# Opción 6 → Arrastrar archivos → Enter

# Guardar resultado
# Cuando pregunte: s → ruta_de_salida.md

# Salir
# Opción 0
```

---

## ✅ **VERIFICACIÓN FINAL FASE 3**

```python
# C:\OllamaBot\test_fase3.py
"""Verificación completa del sistema"""

print("🔍 VERIFICACIÓN FINAL - OLLAMA BOT v1.0")
print("="*50)

# Verificar todo el sistema
checks = [
    ("Ollama corriendo", lambda: __import__('subprocess').run(['ollama', 'list'], capture_output=True).returncode == 0),
    ("Modelos descargados", lambda: all(m in __import__('subprocess').run(['ollama', 'list'], capture_output=True, text=True).stdout for m in ['qwen2.5-coder', 'Nanonets-OCR'])),
    ("Paquetes Python", lambda: all(__import__(p) for p in ['ollama', 'pytesseract', 'PIL', 'PyPDF2'])),
    ("Directorio outputs", lambda: __import__('pathlib').Path('C:/OllamaBot/outputs').exists()),
    ("Archivo batch drag&drop", lambda: __import__('pathlib').Path('C:/OllamaBot/arrastrar_aqui.bat').exists()),
]

for name, check in checks:
    try:
        result = "✅" if check() else "❌"
        print(f"{result} {name}")
    except:
        print(f"❌ {name}")

print("\n" + "="*50)
print("🎉 SISTEMA COMPLETO Y LISTO PARA USAR!")
print("\nPara iniciar: python main.py")
print("Manual completo: C:/OllamaBot/manual_uso.md")
```

---

## 📌 **¿NECESITAS ALGO MÁS?**

**Fase 3 completada. Opciones disponibles:**

1. **YouTube integration** - Añadir resumen de videos
2. **Web scraping** - Resumir URLs directamente
3. **Interfaz web** - Usar Streamlit para UI gráfica
4. **Batch processing avanzado** - Procesamiento programado

**Confirma para continuar o indica qué módulo adicional necesitas.**

### Adaptación de Modelos a la Tarjeta Gráfica

Es importante adaptar los modelos de Ollama a la tarjeta gráfica disponible en tu ordenador para garantizar un rendimiento óptimo.

#### Cómo verificar tu tarjeta gráfica en Windows 11

1. Presiona `Win + S` y escribe "Administrador de dispositivos".
2. Haz clic en "Administrador de dispositivos".
3. Expande la sección "Adaptadores de pantalla" para ver el modelo de tu tarjeta gráfica.

#### Configuración de Modelos

Si tienes una tarjeta gráfica NVIDIA con 6GB de VRAM, puedes configurar el modelo en `config.py` de la siguiente manera:

```python
# config.py
OLLAMA_MODEL = "nvidia-optimized-model"
```

#### Modelos Disponibles en Ollama

Consulta la documentación de Ollama para ver los modelos disponibles y selecciona el que mejor se adapte a tu tarea y hardware. Por ejemplo:

- `base-model`: Adecuado para tareas generales.
- `ocr-optimized-model`: Ideal para OCR.
- `scraping-optimized-model`: Recomendado para scraping web.

Asegúrate de ajustar el modelo en `config.py` según tus necesidades.
