@echo off
REM MPlayer Launcher for Windows
REM This script launches mplayer with proper encoding settings

cd /d "%~dp0"
chcp 65001 > nul
cls

echo Starting MPlayer...
echo.

"C:\Users\VICTUS\Desktop\New folder\.venv\Scripts\python.exe" main.py

pause
