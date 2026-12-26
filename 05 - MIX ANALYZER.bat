@echo off
setlocal
cd /d "%~dp0"
set "FL_MCP_PORT=BUHO_FL_CONNECT"
set "FL_MCP_DIR=%CD%\SISTEMA\.fl-mcp"
"SISTEMA\.venv\Scripts\python.exe" -X utf8 "SISTEMA\buho.py" analizar || goto :error

exit /b 0
:error
echo Revisa 02 - INSTALAR.bat, el puerto MIDI y README.md.
pause
exit /b 1
