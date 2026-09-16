@echo off
title AEGIS AI - Stopping Servers...
color 0C
echo ======================================================================
echo             AEGIS AI - SHUTTING DOWN SERVERS
echo ======================================================================
echo.
echo Stopping Uvicorn / Python Backend processes...
taskkill /F /IM uvicorn.exe /T 2>nul
taskkill /F /IM python.exe /FI "WINDOWTITLE eq AEGIS AI*" 2>nul

echo Stopping Node.js / Vite Frontend processes...
taskkill /F /IM node.exe /FI "WINDOWTITLE eq AEGIS AI*" 2>nul

echo.
echo [DONE] All servers stopped successfully!
echo.
pause
