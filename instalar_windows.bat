@echo off
cd /d "%~dp0"
echo === Creando entorno virtual ===
if not exist ".venv\Scripts\python.exe" py -3 -m venv .venv
if errorlevel 1 goto error
echo === Instalando Django ===
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto error
echo === Preparando la base de datos ===
.venv\Scripts\python.exe manage.py migrate
if errorlevel 1 goto error
echo Instalacion terminada. Ahora ejecuta iniciar_servidor.bat
pause
exit /b 0
:error
echo Ocurrio un error. Revisa el mensaje anterior.
pause
exit /b 1
