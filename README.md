# OllamaBot

## English

### Description

OllamaBot is a unified system that integrates multiple functionalities, such as OCR, document processing, web scraping, and interactive chat. This project is designed to run locally using Ollama's AI models, optimized for hardware with 6GB of VRAM.

### Technologies Used

- Python
- Ollama (local AI models)
- Tesseract/PaddleOCR (for classic OCR)
- JSON for result storage

### Librerías Utilizadas

El proyecto utiliza las siguientes librerías:

#### Librerías estándar de Python

- `pathlib`
- `typing`

#### Librerías externas

- `ollama`
- `pdfplumber`
- `PyPDF2`
- `docx`

#### Módulos internos del proyecto

- `config`
- `output_handlers`

### Main Features

1. Interactive chat for general and technical queries.
2. OCR to extract text from individual images or folders.
3. Document processing for PDF, MD, and TXT formats.
4. Drag-and-drop functionality for file processing.
5. Web scraping to summarize URL content.
6. JSON generation with extracted image information.

### Example Usage

1. Run the main script `main.py`.
2. Select an option from the main menu.
3. Follow the on-screen instructions to interact with the bot's features.

### Ejecución en Windows 10/11

Para ejecutar el proyecto en Windows 10/11, sigue estos pasos:

1. Abre PowerShell:
   - Presiona `Win + S` y escribe "PowerShell".
   - Haz clic en "Windows PowerShell" o "PowerShell".

2. Navega al directorio del proyecto usando el comando `cd`.

3. Ejecuta el script principal con uno de los siguientes comandos:
   - `py main.py`
   - `python main.py`

### Almacenamiento de Resultados

Los resultados generados por el proyecto se guardan en la carpeta `resultados` dentro del directorio del proyecto.

### Created By

This project was developed with the help of artificial intelligence and uses Ollama's local models to ensure privacy and optimal performance on limited hardware.

### License

This project is licensed under the MIT License. See the LICENSE file for details.

### Adaptation of Models to Your GPU

It is important to adapt Ollama models to the GPU available on your computer to ensure optimal performance. This can be done by modifying the configuration in the `config.py` file.

#### How to Check Your GPU on Windows 11

1. Press `Win + S` and type "Device Manager".
2. Click on "Device Manager".
3. Expand the "Display adapters" section to see your GPU model.

#### Example Configuration

If you have an NVIDIA GPU with 6GB of VRAM, you can configure the model in `config.py` as follows:

```python
# config.py
OLLAMA_MODEL = "nvidia-optimized-model"
```

#### Available Models in Ollama

Check Ollama's documentation to see the available models and select the one that best suits your task and hardware. For example:

- `base-model`: Suitable for general tasks.
- `ocr-optimized-model`: Ideal for OCR.
- `scraping-optimized-model`: Recommended for web scraping.

Make sure to adjust the model in `config.py` according to your needs.

---

## Español

### Descripción

OllamaBot es un sistema unificado que integra múltiples funcionalidades, como OCR, procesamiento de documentos, scraping web y chat interactivo. Este proyecto está diseñado para ser ejecutado localmente utilizando modelos de inteligencia artificial de Ollama, optimizados para hardware con 6GB de VRAM.

### Tecnologías Utilizadas

- Python
- Ollama (modelos locales de IA)
- Tesseract/PaddleOCR (para OCR clásico)
- JSON para almacenamiento de resultados

### Funcionalidades Principales

1. Chat interactivo para consultas generales y técnicas.
2. OCR para extraer texto de imágenes individuales o carpetas.
3. Procesamiento de documentos en formatos PDF, MD y TXT.
4. Funcionalidad de arrastrar y soltar para procesar archivos.
5. Scraping web para resumir contenido de URLs.
6. Generación de JSON con información extraída de imágenes.

### Ejemplo de Uso

1. Ejecuta el script principal `main.py`.
2. Selecciona una opción del menú principal.
3. Sigue las instrucciones en pantalla para interactuar con las funcionalidades del bot.

### Creado Por

Este proyecto fue desarrollado con la ayuda de inteligencia artificial y utiliza modelos locales de Ollama para garantizar privacidad y rendimiento óptimo en hardware limitado.

### Licencia

Este proyecto está licenciado bajo la Licencia MIT. Consulta el archivo LICENSE para más detalles.

### Adaptación de Modelos a la Tarjeta Gráfica

Es importante adaptar los modelos de Ollama a la tarjeta gráfica disponible en tu ordenador para garantizar un rendimiento óptimo. Esto se puede hacer modificando la configuración en el archivo `config.py`.

#### Cómo verificar tu tarjeta gráfica en Windows 11

1. Presiona `Win + S` y escribe "Administrador de dispositivos".
2. Haz clic en "Administrador de dispositivos".
3. Expande la sección "Adaptadores de pantalla" para ver el modelo de tu tarjeta gráfica.

#### Ejemplo de Configuración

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
