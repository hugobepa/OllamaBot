# Manual de Instalación (Windows 11)

Esta guía explica cómo instalar y configurar todos los componentes necesarios para el proyecto OllamaBot en Windows 11 utilizando PowerShell y WinGet.

---

## Requisitos Previos

1. **Sistema Operativo**: Windows 11.
2. **Acceso de Administrador**: Asegúrate de tener permisos de administrador.
3. **Conexión a Internet**: Necesaria para descargar dependencias.

---

## Pasos de Instalación

### 1. Instalar Ollama

Ollama es necesario para ejecutar modelos de IA locales.

#### Pasos:

1. Abre PowerShell como Administrador:
   - Presiona `Win + S`, escribe "PowerShell", haz clic derecho y selecciona "Ejecutar como Administrador".

2. Instala Ollama usando WinGet:

   ```powershell
   winget install Ollama.Ollama
   ```

3. Verifica la instalación:

   ```powershell
   ollama --version
   ```

   Ejemplo de salida:

   ```
   Ollama version 1.2.3
   ```

4. Prueba la funcionalidad de Ollama:
   ```powershell
   ollama pull llama2
   ```
   Salida esperada:
   ```
   Successfully pulled model llama2.
   ```

---

### 2. Instalar Python

Python es necesario para ejecutar los scripts del proyecto.

#### Pasos:

1. Instala Python usando WinGet:

   ```powershell
   winget install Python.Python.3
   ```

2. Verifica la instalación:

   ```powershell
   python --version
   ```

   Ejemplo de salida:

   ```
   Python 3.11.4
   ```

3. Asegúrate de que `pip` (gestor de paquetes de Python) esté instalado:
   ```powershell
   pip --version
   ```

---

### 3. Instalar Dependencias del Proyecto

El proyecto requiere librerías específicas de Python.

#### Pasos:

1. Navega al directorio del proyecto:

   ```powershell
   cd path\to\OllamaBot
   ```

2. Instala las dependencias desde `requirements.txt`:

   ```powershell
   pip install -r requirements.txt
   ```

3. Verifica la instalación:
   ```powershell
   pip list
   ```
   Asegúrate de que las siguientes librerías estén listadas:
   - `ollama`
   - `pdfplumber`
   - `PyPDF2`
   - `docx`

---

## Estructura del Proyecto

```plaintext
OllamaBot/
├── main.py
├── config.py
├── documentos.py
├── drag_drop.py
├── ocr_fotos.py
├── scraping.py
├── output_handlers.py
├── resultados/
├── outputs/
├── temp/
└── test_python/
```

---

## Ejecutar el Proyecto

1. Abre PowerShell y navega al directorio del proyecto:

   ```powershell
   cd path\to\OllamaBot
   ```

2. Ejecuta el script principal:

   ```powershell
   python main.py
   ```

3. Sigue las instrucciones en pantalla.

---

## Resolución de Problemas

| Problema               | Solución                                          |
| ---------------------- | ------------------------------------------------- |
| `ollama` no reconocido | Asegúrate de que Ollama esté instalado y en PATH. |
| `python` no reconocido | Asegúrate de que Python esté instalado y en PATH. |
| Librerías faltantes    | Ejecuta `pip install -r requirements.txt`.        |
| Errores de permisos    | Ejecuta PowerShell como Administrador.            |

---

## Enlaces Útiles

- [Documentación de Ollama](https://ollama.ai/docs)
- [Descargas de Python](https://www.python.org/downloads)
- [Documentación de WinGet](https://learn.microsoft.com/en-us/windows/package-manager/winget/)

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
