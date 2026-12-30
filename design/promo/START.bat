@echo off
chcp 65001 >nul
cd /d "%~dp0"
set "BL="
for /d %%d in ("%ProgramFiles%\Blender Foundation\Blender*") do if exist "%%d\blender.exe" set "BL=%%d\blender.exe"
if not defined BL if exist "%ProgramFiles(x86)%\Steam\steamapps\common\Blender\blender.exe" set "BL=%ProgramFiles(x86)%\Steam\steamapps\common\Blender\blender.exe"
if not defined BL (
  echo Blender not found. Install it from https://www.blender.org then run this again.
  pause
  exit /b
)
echo Using "%BL%"
for %%s in (01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17) do "%BL%" -b --python-exit-code 1 -P run.py -- %%s
"%BL%" -b --python-exit-code 1 -P run.py -- join
echo.
echo Finished. Your video is promo.mp4 in this folder.
pause
