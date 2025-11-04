@echo off
echo 设置Defects4J环境 (Java 11)
echo =============================

REM 设置Java 11环境
set JAVA_HOME=e:\PJT\WsPjt\TestCasePODPI\java-11\jdk-11.0.2
set PATH=e:\PJT\WsPjt\TestCasePODPI\java-11\jdk-11.0.2\bin;%PATH%

REM 验证Java版本
echo 当前Java版本:
java -version

echo.
echo Defects4J环境已设置完成！
echo 现在可以运行Defects4J命令
echo.
pause
