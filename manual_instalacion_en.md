# Installation Manual (Windows 11)

This guide explains how to install and configure all necessary components for the OllamaBot project on Windows 11 using PowerShell and WinGet.

---

## Prerequisites

1. **Operating System**: Windows 11.
2. **Administrator Access**: Ensure you have admin rights.
3. **Internet Connection**: Required for downloading dependencies.

---

## Installation Steps

### 1. Install Ollama

Ollama is required to run local AI models.

#### Steps:

1. Open PowerShell as Administrator:
   - Press `Win + S`, type "PowerShell", right-click, and select "Run as Administrator".

2. Install Ollama using WinGet:

   ```powershell
   winget install Ollama.Ollama
   ```

3. Verify the installation:

   ```powershell
   ollama --version
   ```

   Example output:

   ```
   Ollama version 1.2.3
   ```

4. Test Ollama functionality:
   ```powershell
   ollama pull llama2
   ```
   Expected output:
   ```
   Successfully pulled model llama2.
   ```

---

### 2. Install Python

Python is required to run the project scripts.

#### Steps:

1. Install Python using WinGet:

   ```powershell
   winget install Python.Python.3
   ```

2. Verify the installation:

   ```powershell
   python --version
   ```

   Example output:

   ```
   Python 3.11.4
   ```

3. Ensure `pip` (Python package manager) is installed:
   ```powershell
   pip --version
   ```

---

### 3. Install Project Dependencies

The project requires specific Python libraries.

#### Steps:

1. Navigate to the project directory:

   ```powershell
   cd path\to\OllamaBot
   ```

2. Install dependencies from `requirements.txt`:

   ```powershell
   pip install -r requirements.txt
   ```

3. Verify the installation:
   ```powershell
   pip list
   ```
   Ensure the following libraries are listed:
   - `ollama`
   - `pdfplumber`
   - `PyPDF2`
   - `docx`

---

## Project Structure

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

## Running the Project

1. Open PowerShell and navigate to the project directory:

   ```powershell
   cd path\to\OllamaBot
   ```

2. Run the main script:

   ```powershell
   python main.py
   ```

3. Follow the on-screen instructions.

---

## Troubleshooting

| Issue                   | Solution                                |
| ----------------------- | --------------------------------------- |
| `ollama` not recognized | Ensure Ollama is installed and in PATH. |
| `python` not recognized | Ensure Python is installed and in PATH. |
| Missing libraries       | Run `pip install -r requirements.txt`.  |
| Permission errors       | Run PowerShell as Administrator.        |

---

## Useful Links

- [Ollama Documentation](https://ollama.ai/docs)
- [Python Downloads](https://www.python.org/downloads)
- [WinGet Documentation](https://learn.microsoft.com/en-us/windows/package-manager/winget/)

### Adapting Models to Your GPU

It is important to adapt Ollama models to the GPU available on your computer to ensure optimal performance.

#### How to Check Your GPU on Windows 11

1. Press `Win + S` and type "Device Manager".
2. Click on "Device Manager".
3. Expand the "Display adapters" section to see your GPU model.

#### Configuring Models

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
