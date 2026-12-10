@echo off
setlocal
cd /d "%~dp0"
rem Finds Blender and hands over to render_paket.py. To force a path: set BLENDER_EXE below.
set "BLENDER_EXE="

set "BL=%BLENDER_EXE%"
if defined BL if not exist "%BL%" set "BL="
if not defined BL for /d %%D in ("%ProgramFiles%\Blender Foundation\*") do if exist "%%~D\blender.exe" set "BL=%%~D\blender.exe"
if not defined BL if exist "C:\Blender\blender.exe" set "BL=C:\Blender\blender.exe"
if not defined BL if exist "%ProgramFiles(x86)%\Steam\steamapps\common\Blender\blender.exe" set "BL=%ProgramFiles(x86)%\Steam\steamapps\common\Blender\blender.exe"
if not defined BL if exist "%LOCALAPPDATA%\Programs\Blender Foundation\Blender\blender.exe" set "BL=%LOCALAPPDATA%\Programs\Blender Foundation\Blender\blender.exe"
if not defined BL for /f "delims=" %%B in ('where blender 2^>nul') do if not defined BL set "BL=%%B"
if not defined BL goto noblender

"%BL%" -b --factory-startup --python-exit-code 1 -P render_paket.py
pause
exit /b

:noblender
echo Blender tidak ditemukan. Pasang Blender 5.3, atau isi BLENDER_EXE di file ini.
pause
