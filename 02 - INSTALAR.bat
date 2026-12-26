@echo off
setlocal EnableExtensions
cd /d "%~dp0"
set "DEP=SISTEMA\DEPENDENCIAS"
echo BUHO FL CONNECT 2.0 COMMUNITY EDITION - Windows x64
rem La edicion ZIP de GitHub distribuye Python en tres partes.
rem Comprobar el SHA-256 antes de usar el instalador reconstruido.
set "BHPY=%DEP%\python\python-3.12.10-amd64.exe"
if exist "%BHPY%" goto :python_disponible
echo   Preparando el instalador de Python incluido...
set "BHTMP=%BHPY%.%RANDOM%_%RANDOM%.tmp"
if exist "%BHTMP%" goto :error
copy /b "%BHPY%.part1"+"%BHPY%.part2"+"%BHPY%.part3" "%BHTMP%" >nul || goto :error
powershell.exe -NoProfile -Command "$ErrorActionPreference='Stop'; if ((Get-FileHash -Algorithm SHA256 -LiteralPath $env:BHTMP).Hash -ne '67b5635e80ea51072b87941312d00ec8927c4db9ba18938f7ad2d27b328b95fb') { exit 1 }" || goto :error
move /-y "%BHTMP%" "%BHPY%" >nul || goto :error
:python_disponible
set "PY="
for /f "usebackq delims=" %%P in (`py -3.12 -c "import sys;print(sys.executable)" 2^>nul`) do set "PY=%%P"
if not defined PY if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" set "PY=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if defined PY (echo   Ya instalado.& goto :pyok)
echo   Instalando Python 3.12.10 incluido (solo para este usuario)...
powershell.exe -NoProfile -Command "if ((Get-FileHash -Algorithm SHA256 -LiteralPath 'SISTEMA\DEPENDENCIAS\python\python-3.12.10-amd64.exe').Hash -ne '67b5635e80ea51072b87941312d00ec8927c4db9ba18938f7ad2d27b328b95fb') { exit 1 }" || goto :error
"%DEP%\python\python-3.12.10-amd64.exe" /quiet InstallAllUsers=0 PrependPath=0 Include_launcher=0 Include_test=0 || goto :error
set "PY=%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
if not exist "%PY%" goto :error
:pyok
"%PY%" -X utf8 "SISTEMA\instalar.py" || goto :error
if /i not "%~1"=="--auto" pause
exit /b 0
:error
echo Instalacion incompleta. Revisa el mensaje y README.md.
if /i not "%~1"=="--auto" pause
exit /b 1
