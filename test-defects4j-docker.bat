@echo off
echo Testing DEFECTS4J Docker Environment
echo ====================================

REM Quick test of DEFECTS4J functionality
docker run --rm ^
    -v e:\PJT\WsPjt\TestCasePODPI:/workspace ^
    -w /workspace ^
    woffee/defects4j:latest ^
    defects4j info

echo.
echo Testing DEFECTS4J project list...
docker run --rm ^
    -v e:\PJT\WsPjt\TestCasePODPI:/workspace ^
    -w /workspace ^
    woffee/defects4j:latest ^
    defects4j projects

echo.
echo Docker test completed!
pause
