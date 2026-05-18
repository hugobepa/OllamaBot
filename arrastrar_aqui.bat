@echo off
title Ollama Bot - Drag & Drop
echo ========================================
echo   OLLAMA BOT - Arrastra archivos aqui
echo ========================================
echo.
echo Instrucciones:
echo 1. Arrastra archivos a esta ventana
echo 2. Presiona Enter
echo 3. Espera el procesamiento
echo.
set /p files="Archivos: "
python "C:\OllamaBot\drag_drop.py" %files%
pause
