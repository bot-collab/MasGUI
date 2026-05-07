@echo off
title MAS GUI Builder
echo ============================================
echo   MAS GUI - Build Script
echo ============================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Download from https://python.org
    pause
    exit /b 1
)

:: Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
echo.

:: Install PyInstaller
echo Installing PyInstaller...
pip install pyinstaller
echo.

:: Build
echo Building MAS_GUI.exe...
pyinstaller --onefile --windowed --name="MAS_GUI" --clean main.py
echo.

if exist "dist\MAS_GUI.exe" (
    echo ============================================
    echo   BUILD SUCCESSFUL!
    echo   Output: dist\MAS_GUI.exe
    echo ============================================
    echo.
    echo Copy MAS_GUI.exe to the MAS root folder
    echo (next to Separate-Files-Version folder)
    echo to use it.
) else (
    echo ============================================
    echo   BUILD FAILED
    echo ============================================
)

echo.
pause
