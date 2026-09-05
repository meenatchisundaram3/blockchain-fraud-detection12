@echo off
title AEGIS AI - Docker Registry Pusher
color 0B
echo ======================================================================
echo             AEGIS AI - DOCKER CONTAINER REGISTRY PUSHER
echo ======================================================================
echo.
echo Select an option:
echo   [1] Push to GitHub Container Registry (ghcr.io)
echo   [2] Push to Docker Hub (docker.io / meenatchisundaram05)
echo   [3] Push to ALL (Both GHCR and Docker Hub)
echo.

set /p REGISTRY_CHOICE="Enter your choice [1, 2, or 3] (Default: 2): "
if "%REGISTRY_CHOICE%"=="" set REGISTRY_CHOICE=2

if "%REGISTRY_CHOICE%"=="1" goto PUSH_GHCR
if "%REGISTRY_CHOICE%"=="2" goto PUSH_DOCKERHUB
if "%REGISTRY_CHOICE%"=="3" goto PUSH_ALL

:PUSH_GHCR
echo.
echo ======================================================================
echo   [1/2] AUTHENTICATING WITH GITHUB CONTAINER REGISTRY (ghcr.io)
echo ======================================================================
echo Please enter your GitHub Personal Access Token (PAT) when prompted.
echo.
docker login ghcr.io -u meenatchisundaram3
if errorlevel 1 (
    echo [ERROR] GitHub authentication failed.
    goto END
)

echo.
echo Tagging and pushing Backend to GHCR...
docker tag finalyearproject-backend:latest ghcr.io/meenatchisundaram3/blockchain-fraud-backend:latest
docker push ghcr.io/meenatchisundaram3/blockchain-fraud-backend:latest

echo.
echo Tagging and pushing Frontend to GHCR...
docker tag finalyearproject-frontend:latest ghcr.io/meenatchisundaram3/blockchain-fraud-frontend:latest
docker push ghcr.io/meenatchisundaram3/blockchain-fraud-frontend:latest

echo.
echo [SUCCESS] Pushed all containers to GitHub Container Registry!
goto END

:PUSH_DOCKERHUB
echo.
echo ======================================================================
echo   [2/2] AUTHENTICATING WITH DOCKER HUB (meenatchisundaram05)
echo ======================================================================
docker login -u meenatchisundaram05
if errorlevel 1 (
    echo [ERROR] Docker Hub authentication failed.
    goto END
)

echo.
echo Tagging and pushing Backend to Docker Hub...
docker tag finalyearproject-backend:latest meenatchisundaram05/blockchain-fraud-backend:latest
docker push meenatchisundaram05/blockchain-fraud-backend:latest

echo.
echo Tagging and pushing Frontend to Docker Hub...
docker tag finalyearproject-frontend:latest meenatchisundaram05/blockchain-fraud-frontend:latest
docker push meenatchisundaram05/blockchain-fraud-frontend:latest

echo.
echo ======================================================================
echo   [SUCCESS] Pushed all containers to Docker Hub (meenatchisundaram05)!
echo ======================================================================
goto END

:PUSH_ALL
echo.
echo ======================================================================
echo   STEP 1: GITHUB CONTAINER REGISTRY (ghcr.io)
echo ======================================================================
echo Enter your GitHub PAT for user 'meenatchisundaram3':
docker login ghcr.io -u meenatchisundaram3

echo.
echo Pushing Backend & Frontend to GHCR...
docker tag finalyearproject-backend:latest ghcr.io/meenatchisundaram3/blockchain-fraud-backend:latest
docker tag finalyearproject-frontend:latest ghcr.io/meenatchisundaram3/blockchain-fraud-frontend:latest
docker push ghcr.io/meenatchisundaram3/blockchain-fraud-backend:latest
docker push ghcr.io/meenatchisundaram3/blockchain-fraud-frontend:latest

echo.
echo ======================================================================
echo   STEP 2: DOCKER HUB (docker.io / meenatchisundaram05)
echo ======================================================================
docker login -u meenatchisundaram05

echo.
echo Pushing Backend & Frontend to Docker Hub...
docker tag finalyearproject-backend:latest meenatchisundaram05/blockchain-fraud-backend:latest
docker tag finalyearproject-frontend:latest meenatchisundaram05/blockchain-fraud-frontend:latest
docker push meenatchisundaram05/blockchain-fraud-backend:latest
docker push meenatchisundaram05/blockchain-fraud-frontend:latest

echo.
echo ======================================================================
echo   [COMPLETE] ALL CONTAINERS SUCCESSFULLY PUSHED TO BOTH REGISTRIES!
echo ======================================================================

:END
echo.
pause
