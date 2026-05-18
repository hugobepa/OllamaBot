# C:\OllamaBot\chat_simple.py
"""
Módulo de chat simple sin archivos de lectura.
Usa qwen2.5-coder:7b para respuestas de programación y conversación general.
"""

import ollama
from config import MODELS, MAX_CONTEXT, get_resultado_path
from pathlib import Path
from typing import Optional

class SimpleChat:
    def __init__(self):
        self.model = MODELS["chat"]
        self.history = []

    def send(self, prompt: str, save: bool = False, output_path: Optional[str] = None) -> str:
        """
        Envía un prompt al modelo.

        Args:
            prompt: Texto del usuario
            save: Si True, guarda la respuesta en archivo
            output_path: Ruta completa para guardar (ej: "C:/ruta/archivo.md")

        Returns:
            Respuesta del modelo
        """
        # Añadir mensaje al historial
        self.history.append({"role": "user", "content": prompt})

        # Limitar historial si es muy largo (por VRAM)
        if len(self.history) > 20:
            self.history = self.history[-10:]

        try:
            response = ollama.chat(
                model=self.model,
                messages=self.history,
                options={
                    "num_ctx": MAX_CONTEXT,
                    "temperature": 0.7
                }
            )
            answer = response['message']['content']

            # Guardar respuesta en historial
            self.history.append({"role": "assistant", "content": answer})

            # Guardar en archivo si se solicita
            if save:
                self._save_output(prompt, answer, output_path)

            return answer

        except Exception as e:
            return f"❌ Error: {e}\n\nSugerencia: Verifica que Ollama esté ejecutándose (ollama serve)"

    def _save_output(self, prompt: str, answer: str, path: Optional[str] = None):
        """Guarda la conversación en archivos .txt y .md con el mismo nombre base"""
        if not path:
            out_txt = get_resultado_path("chat-simple")
        else:
            out_input = Path(path)
            if out_input.suffix.lower() == ".md":
                out_txt = out_input.with_suffix(".txt")
            elif out_input.suffix.lower() == ".txt":
                out_txt = out_input
            else:
                out_txt = out_input.with_suffix(".txt")

        out_md = out_txt.with_suffix(".md")
        out_txt.parent.mkdir(parents=True, exist_ok=True)

        with open(out_txt, 'w', encoding='utf-8') as f:
            f.write(f"Pregunta: {prompt}\n\nRespuesta:\n{answer}\n")

        with open(out_md, 'w', encoding='utf-8') as f:
            f.write(
                "# Conversacion guardada\n\n"
                f"## Pregunta\n\n{prompt}\n\n"
                f"## Respuesta\n\n{answer}\n"
            )

        print(f"💾 Respuesta guardada en: {out_txt}")
        print(f"💾 Respuesta guardada en: {out_md}")

    def clear(self):
        """Limpia el historial de conversación"""
        self.history = []
        print("🧹 Historial limpiado")

    def interactive(self):
        """Modo interactivo para chat continuo CON OPCIÓN DE VOLVER"""
        print("\n" + "="*60)
        print("💬 MODO CHAT SIMPLE - qwen2.5-coder:7b")
        print("="*60)
        print("📌 COMANDOS ESPECIALES:")
        print("   /save  - Guardar última respuesta (auto-nombre en resultados/)")
        print("   /clear - Limpiar historial")
        print("   /menu  - 🔄 VOLVER AL MENÚ PRINCIPAL")
        print("   /exit  - Salir del programa")
        print("-"*60)

        while True:
            user_input = input("\nTú: ").strip()

            # COMANDO PARA VOLVER AL MENÚ
            if user_input.lower() == '/menu':
                print("\n🔄 Volviendo al menú principal...")
                return  # <-- ESTO VUELVE AL MENÚ PRINCIPAL

            elif user_input.lower() == '/exit':
                print("👋 ¡Hasta luego!")
                exit(0)  # Sale del programa completo

            elif user_input.lower() == '/clear':
                self.clear()
                continue

            elif user_input.startswith('/save'):
                parts = user_input.split(maxsplit=1)
                path = parts[1] if len(parts) > 1 else None
                if self.history:
                    last_prompt = self.history[-2]['content'] if len(self.history) >= 2 else ""
                    last_answer = self.history[-1]['content'] if self.history else ""
                    self._save_output(last_prompt, last_answer, path)
                else:
                    print("❌ No hay conversación para guardar")
                continue

            # Procesar mensaje normal
            print("🤖 Pensando...", end=" ", flush=True)
            response = self.send(user_input)
            print(f"\n🤖 {response}")

            guardar = input("\n💾 ¿Guardar respuesta? (s/n): ").strip().lower()
            if guardar == 's':
                self._save_output(user_input, response)


# EJEMPLOS DE USO
if __name__ == "__main__":
    chat = SimpleChat()
    chat.interactive()
