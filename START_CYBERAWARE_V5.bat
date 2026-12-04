@echo off
setlocal
cd /d "%~dp0"
if errorlevel 1 (
  echo Could not open the CyberAware folder.
  pause
  exit /b 1
)
REM /K makes the console remain visible even when an error occurs.
"%ComSpec%" /D /K "call RUN_CYBERAWARE.cmd"
