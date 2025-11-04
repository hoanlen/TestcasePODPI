@echo off
echo Starting DEFECTS4J Docker Environment
echo =====================================

REM Check if Docker Desktop is running
docker version >nul 2>&1
if %errorlevel% neq 0 (
    echo Docker Desktop is not running! Please start Docker Desktop first.
    echo.
    echo Steps to start Docker Desktop:
    echo 1. Launch Docker Desktop from Start Menu
    echo 2. Wait for Docker to start (green status)
    echo 3. Run this script again
    echo.
    pause
    exit /b 1
)

echo Docker is running, starting DEFECTS4J container...

REM Pull and run DEFECTS4J Docker image
docker run -it --rm ^
    -v e:\PJT\WsPjt\TestCasePODPI:/workspace ^
    -w /workspace ^
    --name defects4j-container ^
    woffee/defects4j:latest ^
    /bin/bash

echo.
echo DEFECTS4J Docker session ended.
pause
