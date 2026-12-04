@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title CyberAware - Windows Launch Diagnostics
color 07
echo.
echo ============================================================
echo   CYBERAWARE V5.2 - SAFE LAUNCHER
 echo ============================================================
echo Current folder: %CD%
echo.
if not exist "app.py" goto missing_files
if not exist "models\CatBoost_RO1_Selected_19Predictors.cbm" goto missing_files
if not exist "bootstrap_cyberaware.py" goto missing_files
set "PYEXEC="
where py >nul 2>&1
if not errorlevel 1 (
   py -3 -c "import sys; print(sys.version_info[:2])" >nul 2>&1
   if not errorlevel 1 set "PYEXEC=py -3"
)
if not defined PYEXEC (
   where python >nul 2>&1
   if not errorlevel 1 set "PYEXEC=python"
)
if not defined PYEXEC goto missing_python
echo Python command: %PYEXEC%
%PYEXEC% -u bootstrap_cyberaware.py
set "EXITCODE=%ERRORLEVEL%"
echo.
if "%EXITCODE%"=="0" (
 echo CyberAware has stopped. You can close this window.
) else (
 echo CyberAware could not start. Error code: %EXITCODE%
 echo See the launch log in this folder: cyberaware_launch_log.txt
 echo Copy the last 20 lines to ChatGPT for debugging.
)
echo.
echo This console will stay OPEN so you can read messages.
exit /b %EXITCODE%
:missing_files
echo ERROR: Required files are missing in this folder.
echo Please right-click the ZIP and select Extract All first.
echo Then open the extracted folder and double-click START_CYBERAWARE_V5.bat
exit /b 2
:missing_python
echo ERROR: Windows could not find Python.
echo Install Python and enable the Python launcher or PATH.
echo If Python is already installed, send this message to ChatGPT.
exit /b 3
