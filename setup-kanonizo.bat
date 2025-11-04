@echo off
echo Setting up Kanonizo Environment (Java 8 + JavaFX)
echo ================================================

REM Set Java 8 environment
set JAVA_HOME=C:\Program Files\Java\jdk1.8.0_311
set PATH=C:\Program Files\Java\jdk1.8.0_311\bin;%PATH%

REM Verify Java version
echo Current Java version:
java -version

echo.
echo Kanonizo environment is ready!
echo You can now run: mvn clean compile
echo.
pause
