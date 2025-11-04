@echo off
echo DEFECTS4J Interactive Shell
echo ===========================

REM Start interactive shell with DEFECTS4J
docker run -it --rm ^
    -v e:\PJT\WsPjt\TestCasePODPI:/workspace ^
    -w /workspace ^
    --name defects4j-interactive ^
    woffee/defects4j:latest ^
    /bin/bash

echo.
echo Session ended. Your files are saved in: e:\PJT\WsPjt\TestCasePODPI
