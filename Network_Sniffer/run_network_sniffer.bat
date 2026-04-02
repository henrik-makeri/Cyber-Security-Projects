@echo off
setlocal

cd /d "%~dp0"
title Network Sniffer Launcher

echo ==========================================
echo           Network Sniffer Launcher
echo ==========================================
echo.
echo Choose a mode:
echo   1. Live ARP table from this machine
echo   2. Demo mode using bundled sample data
echo.
set /p MODE=Enter 1 or 2, then press Enter: 

set "PY_CMD="
where python >nul 2>nul && set "PY_CMD=python"
if not defined PY_CMD (
    where py >nul 2>nul && set "PY_CMD=py"
)

if not defined PY_CMD (
    echo.
    echo Python was not found on this system.
    echo Install Python and make sure it is available in PATH.
    echo.
    pause
    exit /b 1
)

echo.
if "%MODE%"=="2" (
    %PY_CMD% app.py --sample
) else (
    %PY_CMD% app.py
)

echo.
pause
