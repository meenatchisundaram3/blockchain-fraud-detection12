@echo off
title AEGIS AI - Launching Full-Stack Platform...
color 0B
echo ======================================================================
echo             AEGIS AI - ONE-CLICK LAUNCHER
echo ======================================================================
echo.
echo [1/3] Starting FastAPI Backend (Port 8000)...
start "AEGIS AI - Backend API" cmd /k "cd /d "%~dp0backend" && "%~dp0backend\.venv\Scripts\python.exe" -m uvicorn app.main:app --reload --port 8000"

echo [2/3] Starting React Frontend (Port 5173)...
start "AEGIS AI - Frontend UI" cmd /k "cd /d "%~dp0frontend" && npm run dev"

echo [3/3] Waiting for servers to initialize...
timeout /t 3 /nobreak >nul

echo.
echo ======================================================================
echo   SUCCESS! OPENING AEGIS AI DASHBOARD IN YOUR BROWSER...
echo ======================================================================
start http://localhost:5173

echo.
echo To stop the servers, simply close the opened Backend and Frontend windows.
echo.
pause
