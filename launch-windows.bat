@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>&1
if %errorlevel% equ 0 (
    python sticker_converter_ui.py
    goto :eof
)

where py >nul 2>&1
if %errorlevel% equ 0 (
    py -3 sticker_converter_ui.py
    goto :eof
)

echo Python not found. Attempting to install Python 3...
where winget >nul 2>&1
if %errorlevel% equ 0 (
    winget install --id Python.Python.3.12 -e --accept-source-agreements --accept-package-agreements
    if %errorlevel% equ 0 (
        echo Python installed. Please close and re-run this launcher if PATH has not refreshed yet.
        pause
        exit /b 0
    )
)

echo Downloading official Python installer...
set "PY_INST=%TEMP%\python-installer.exe"
powershell -NoProfile -Command "Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.12.9/python-3.12.9-amd64.exe' -OutFile '%PY_INST%'"
if exist "%PY_INST%" (
    "%PY_INST%" /quiet InstallAllUsers=0 PrependPath=1 Include_test=0
    del "%PY_INST%"
    echo Python installed. Please re-run this launcher.
    pause
    exit /b 0
)

echo Failed to install Python automatically. Please install Python 3 from https://www.python.org/
pause
exit /b 1
