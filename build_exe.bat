@echo off
python -m PyInstaller --onefile --windowed gui.py
if %ERRORLEVEL% neq 0 (
    echo Build failed.
    exit /b %ERRORLEVEL%
)
echo Build complete. Find your EXE in dist\gui.exe
