@echo off
rem CraftyRust · запуск Arclight 1.20.1 (Windows)
chcp 65001 >nul
cd /d "%~dp0"

set REQUIRED_JAVA=17
if defined JAVA17_HOME (set "JAVA=%JAVA17_HOME%\bin\java.exe") else (set "JAVA=java")
if not defined ARCLIGHT_JAR set ARCLIGHT_JAR=arclight.jar
if not defined RAM set RAM=6G

rem Шукаємо рядок виду: version "17.x (крапка в шаблоні = будь-який символ, тут лапка)
"%JAVA%" -version 2>&1 | findstr /r /c:"version .%REQUIRED_JAVA%\." >nul
if errorlevel 1 (
  echo Потрібна Java %REQUIRED_JAVA%. Знайдено:
  "%JAVA%" -version
  echo Вкажи JAVA17_HOME, напр. C:\Program Files\Eclipse Adoptium\jdk-17...
  pause
  exit /b 1
)

rem Прапорці Aikar для G1GC (Java 17)
"%JAVA%" -Xms%RAM% -Xmx%RAM% -XX:+UseG1GC -XX:+ParallelRefProcEnabled -XX:MaxGCPauseMillis=200 -XX:+UnlockExperimentalVMOptions -XX:+DisableExplicitGC -XX:+AlwaysPreTouch -XX:G1NewSizePercent=30 -XX:G1MaxNewSizePercent=40 -XX:G1HeapRegionSize=8M -XX:G1ReservePercent=20 -XX:G1HeapWastePercent=5 -XX:G1MixedGCCountTarget=4 -XX:InitiatingHeapOccupancyPercent=15 -XX:G1MixedGCLiveThresholdPercent=90 -XX:G1RSetUpdatingPauseTimePercent=5 -XX:SurvivorRatio=32 -XX:+PerfDisableSharedMem -XX:MaxTenuringThreshold=1 -Dusing.aikars.flags=https://mcflags.emc.gs -Daikars.new.flags=true -jar "%ARCLIGHT_JAR%" nogui
pause
