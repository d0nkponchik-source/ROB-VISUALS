@echo off
cd /d "%~dp0"
py -m pip install --upgrade pyinstaller
py -m PyInstaller --noconfirm --clean --onefile --windowed --name ROB-VISUALS launcher.py
echo.
echo Finished. EXE is in dist\ROB-VISUALS.exe
pause
