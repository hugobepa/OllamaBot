# C:\OllamaBot\scraping.py
"""
Módulo de Web Scraping para resumir URLs directamente.
Usa requests + BeautifulSoup para extraer texto de páginas web.
"""

import requests
from bs4 import BeautifulSoup
from typing import Optional
from pathlib import Path

from config import MODELS, MAX_CONTEXT, get_resultado_path
import ollama
from output_handlers import OutputHandler


class WebScraper:
    """Scraper para obtener y analizar contenido de URLs."""

    def __init__(self):
        self.default_headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.max_chars = 10000  # Limitar para no saturar contexto

    def scrape_url(self, url: str, timeout: int = 10) -> str:
        """
        Extrae texto de una URL.

        Args:
            url: URL a scrapear
            timeout: Timeout en segundos

        Returns:
            Texto extraído o mensaje de error
        """
        try:
            response = requests.get(url, headers=self.default_headers, timeout=timeout)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')

            # Eliminar elementos no deseados
            for element in soup(['script', 'style', 'nav', 'footer', 'header', 'aside']):
                element.decompose()

            # Extraer texto
            text = soup.get_text(separator=' ', strip=True)

            # Limpiar espacios múltiples
            import re
            text = re.sub(r'\s+', ' ', text)

            # Truncar si es muy largo
            if len(text) > self.max_chars:
                text = text[:self.max_chars] + f"\n\n[CONTENIDO TRUNCADO - {len(text)} caracteres totales]"

            return text

        except requests.exceptions.Timeout:
            return f"❌ Timeout al conectar con {url}"
        except requests.exceptions.ConnectionError:
            return f"❌ Error de conexión con {url}"
        except requests.exceptions.HTTPError as e:
            return f"❌ Error HTTP {e.response.status_code} para {url}"
        except Exception as e:
            return f"❌ Error scraping: {e}"

    def query_url(self, url: str, prompt: str, model: str = None) -> str:
        """
        Analiza el contenido de una URL con un prompt específico.

        Args:
            url: URL a analizar
            prompt: Pregunta/instrucción sobre el contenido
            model: Modelo Ollama a usar (default: chat)

        Returns:
            Respuesta del modelo
        """
        if model is None:
            model = MODELS["chat"]

        print(f"🌐 Scraping: {url}")
        content = self.scrape_url(url)

        if content.startswith("❌"):
            return content

        print(f"📄 Contenido extraído: {len(content)} caracteres")

        full_prompt = f"""
Analiza el siguiente contenido extraído de {url}:

---
{content}
---

INSTRUCCIÓN: {prompt}

Responde de manera clara y estructurada. Si la información no está disponible, indícalo.
"""

        try:
            response = ollama.generate(
                model=model,
                prompt=full_prompt,
                options={"num_ctx": MAX_CONTEXT, "temperature": 0.3}
            )
            return response['response']
        except Exception as e:
            return f"❌ Error al consultar Ollama: {e}"

    def summarize_url(self, url: str, model: str = None) -> str:
        """
        Resume el contenido de una URL.

        Args:
            url: URL a resumir
            model: Modelo Ollama a usar

        Returns:
            Resumen del contenido
        """
        return self.query_url(url, "Resume este contenido en español. Incluye los puntos principales y temas tratados.", model)

    def interactive_scrape(self):
        """Modo interactivo para web scraping."""
        print("\n" + "="*60)
        print("🌐 WEB SCRAPING - Resumir URL")
        print("="*60)
        print("📌 COMANDOS:")
        print("   /menu  - 🔄 VOLVER AL MENÚ PRINCIPAL")
        print("   /exit  - Salir del programa")
        print("-"*60)

        while True:
            url = input("\n🌐 URL a scrapear: ").strip()

            if url.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return

            if url.lower() == '/exit':
                print("👋 ¡Hasta luego!")
                exit(0)

            if not url.startswith(('http://', 'https://')):
                print("❌ URL inválida. Debe empezar con http:// o https://")
                continue

            prompt = input("❓ ¿Qué quieres saber de esta página? (Enter para resumen): ").strip() or "Resume el contenido principal"

            result = self.query_url(url, prompt)
            print(f"\n📄 RESULTADO:\n{result}\n")

            guardar = input("💾 ¿Guardar resultado? (s/n): ").strip().lower()
            if guardar == 's':
                out = get_resultado_path("web")
                content = f"URL: {url}\nPregunta: {prompt}\n\nResultado:\n{result}\n"
                metadata = {
                    "title": "Resultado Web Scraping",
                    "url": url,
                    "pregunta": prompt
                }
                saved_txt, saved_md = OutputHandler.save_text_and_markdown(
                    content,
                    str(out),
                    metadata
                )
                print(f"💾 Guardado en: {saved_txt}")
                print(f"💾 Guardado en: {saved_md}")

            input("\n🔹 Presiona Enter para continuar o escribe /menu para volver...")


# EJEMPLO DE USO
if __name__ == "__main__":
    scraper = WebScraper()

    # Ejemplo simple
    # url = "https://example.com"
    # content = scraper.scrape_url(url)
    # print(content)

    # Ejemplo con análisis
    # result = scraper.query_url("https://news.ycombinator.com", "Resume las noticias principales")
    # print(result)