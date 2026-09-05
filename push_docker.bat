@echo off
echo ===================================================
echo   AEGIS AI - DOCKER CONTAINER REGISTRY PUSHER
echo ===================================================
echo.

set /p REGISTRY_CHOICE="Push to (1) GitHub Container Registry (ghcr.io) or (2) Docker Hub? [1/2]: "

if "%REGISTRY_CHOICE%"=="2" (
    echo.
    echo Logging in to Docker Hub...
    docker login
    echo.
    echo Tagging images for Docker Hub...
    docker tag finalyearproject-backend:latest meenatchisundaram3/blockchain-fraud-backend:latest
    docker tag finalyearproject-frontend:latest meenatchisundaram3/blockchain-fraud-frontend:latest
    echo.
    echo Pushing backend image...
    docker push meenatchisundaram3/blockchain-fraud-backend:latest
    echo.
    echo Pushing frontend image...
    docker push meenatchisundaram3/blockchain-fraud-frontend:latest
    echo.
    echo ===================================================
    echo   DOCKER HUB PUSH COMPLETED SUCCESSFULLY!
    echo ===================================================
) else (
    echo.
    echo To push to ghcr.io, login with your GitHub Username and Personal Access Token (PAT).
    echo Generate a PAT with 'write:packages' scope at: https://github.com/settings/tokens
    echo.
    docker login ghcr.io -u meenatchisundaram3
    echo.
    echo Tagging images for GHCR...
    docker tag finalyearproject-backend:latest ghcr.io/meenatchisundaram3/blockchain-fraud-backend:latest
    docker tag finalyearproject-frontend:latest ghcr.io/meenatchisundaram3/blockchain-fraud-frontend:latest
    echo.
    echo Pushing backend image to ghcr.io...
    docker push ghcr.io/meenatchisundaram3/blockchain-fraud-backend:latest
    echo.
    echo Pushing frontend image to ghcr.io...
    docker push ghcr.io/meenatchisundaram3/blockchain-fraud-frontend:latest
    echo.
    echo ===================================================
    echo   GHCR PUSH COMPLETED SUCCESSFULLY!
    echo ===================================================
)

pause
