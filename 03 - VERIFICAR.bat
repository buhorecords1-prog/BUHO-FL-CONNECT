@echo off
setlocal
cd /d "%~dp0"
set "FL_MCP_PORT=BUHO_FL_CONNECT"
set "FL_MCP_DIR=%CD%\SISTEMA\.fl-mcp"
"SISTEMA\.venv\Scripts\python.exe" -X utf8 "SISTEMA\buho.py" verificar || goto :error
"SISTEMA\.venv\Scripts\fl-mcp.exe" doctor || goto :error
where ffmpeg >nul 2>&1 || echo FFmpeg opcional ausente.
where ffprobe >nul 2>&1 || echo ffprobe opcional ausente.
pause
exit /b 0
:error
echo Revisa 02 - INSTALAR.bat, el puerto MIDI y README.md.
pause
exit /b 1
