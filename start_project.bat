@echo off
title AEGIS AI - Launching Full-Stack Platform...
color 0B
echo ======================================================================
echo             AEGIS AI - ONE-CLICK LAUNCHER
echo ======================================================================
echo.

echo [1/4] Cleaning up any old background processes on ports 8000 & 5173...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":8000" ^| findstr "LISTENING"') do taskkill /F /PID %%a 2>nul
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":5173" ^| findstr "LISTENING"') do taskkill /F /PID %%a 2>nul
timeout /t 1 /nobreak >nul

echo [2/4] Starting FastAPI Backend (Port 8000)...
start "AEGIS AI - Backend API" cmd /k "cd /d "%~dp0backend" && "%~dp0backend\.venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload"

echo [3/4] Starting React Frontend (Port 5173)...
start "AEGIS AI - Frontend UI" cmd /k "cd /d "%~dp0frontend" && npm run dev -- --host 127.0.0.1 --port 5173"

echo [4/4] Waiting for servers to initialize...
timeout /t 3 /nobreak >nul

echo.
echo ======================================================================
echo   SUCCESS! OPENING AEGIS AI DASHBOARD IN YOUR BROWSER...
echo ======================================================================
start http://localhost:5173

echo.
echo Dashboard URL: http://localhost:5173
echo API Docs URL:  http://localhost:8000/docs
echo.
echo To stop the platform later, run stop_project.bat or close the windows.
echo.
pause
