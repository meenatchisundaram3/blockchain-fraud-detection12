@echo off
setlocal
title AEGIS AI - Launching Full-Stack Platform
color 0B

set "AEGIS_PY=.venv\Scripts\python.exe"
if not exist "%~dp0backend\%AEGIS_PY%" set "AEGIS_PY=venv\Scripts\python.exe"
if not exist "%~dp0backend\%AEGIS_PY%" (
    echo Backend setup is missing. Create the virtual environment and install backend requirements.
    echo See Option C in README.md.
    goto :failed
)
where npm >nul 2>nul
if errorlevel 1 (
    echo Node.js and npm are required. See Option C in README.md.
    goto :failed
)
if not exist "%~dp0frontend\node_modules\.bin\vite.cmd" (
    echo Frontend dependencies are missing. Run npm ci in the frontend folder.
    goto :failed
)

echo Starting the AEGIS AI API on port 8000...
start "AEGIS AI - Backend API" /D "%~dp0backend" cmd /k %AEGIS_PY% -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

for /L %%I in (1,1,30) do (
    curl.exe -fsS --max-time 2 http://127.0.0.1:8000/api/v1/openapi.json >nul 2>nul
    if not errorlevel 1 goto :start_frontend
    timeout /t 1 /nobreak >nul
)
echo The API did not start on port 8000. Check the AEGIS AI Backend API window for the error.
goto :failed

:start_frontend
echo Starting the AEGIS AI frontend on port 5173...
start "AEGIS AI - Frontend UI" /D "%~dp0frontend" cmd /k npm run dev -- --host 127.0.0.1 --port 5173 --strictPort

for /L %%I in (1,1,30) do (
    curl.exe -fsS --max-time 2 http://127.0.0.1:5173/api/v1/openapi.json >nul 2>nul
    if not errorlevel 1 goto :open_dashboard
    timeout /t 1 /nobreak >nul
)
echo The frontend could not reach the API. Check the AEGIS AI Frontend UI window.
goto :failed

:open_dashboard
start "" http://127.0.0.1:5173
echo Dashboard: http://127.0.0.1:5173
echo API docs: http://127.0.0.1:8000/api/v1/docs
echo Close the two AEGIS AI server windows to stop the app.
exit /b 0

:failed
pause
exit /b 1
