@echo off
set "PATH=%LOCALAPPDATA%\Microsoft\WinGet\Links;%PATH%"
setlocal
cd /d "%~dp0"
echo ===== Blender render: frames on your GPU, then glow + captions + sound =====
rem ==== set these per video (or edit here) ====
set "LAST=1974"
set "NAME=lotere_ujicoba"
rem ENGINE: EEVEE = fast, uses any GPU (default).  CYCLES = auto-picks OptiX/CUDA/HIP, falls back to CPU (slower, nicer light).
if not defined ENGINE set "ENGINE=EEVEE"
if not defined SAMPLES set "SAMPLES=16"
rem Optional: put the full path to blender.exe here if it is not found automatically, e.g. D:\Blender\blender.exe
set "BLENDER_EXE="
rem ============================================
where ffmpeg >nul 2>nul || (echo ffmpeg is missing. Open Command Prompt and run: winget install ffmpeg & pause & exit /b)
where python >nul 2>nul || (echo Python is missing. & pause & exit /b)
set "BL=%BLENDER_EXE%"
if defined BL if not exist "%BL%" set "BL="
rem newest Blender wins (folders sort by name, last one found is kept); checks both Program Files and the Blender Foundation folder
if not defined BL for /d %%D in ("%ProgramFiles%\Blender Foundation\*") do if exist "%%~D\blender.exe" set "BL=%%~D\blender.exe"
if not defined BL for /d %%D in ("%ProgramFiles(x86)%\Blender Foundation\*") do if exist "%%~D\blender.exe" set "BL=%%~D\blender.exe"
if not defined BL if exist "C:\Blender\blender.exe" set "BL=C:\Blender\blender.exe"
if not defined BL if exist "%ProgramFiles(x86)%\Steam\steamapps\common\Blender\blender.exe" set "BL=%ProgramFiles(x86)%\Steam\steamapps\common\Blender\blender.exe"
if not defined BL if exist "%LOCALAPPDATA%\Programs\Blender Foundation\Blender\blender.exe" set "BL=%LOCALAPPDATA%\Programs\Blender Foundation\Blender\blender.exe"
if not defined BL for /f "delims=" %%B in ('where blender 2^>nul') do if not defined BL set "BL=%%B"
if not defined BL (echo Could not find Blender. Set BLENDER_EXE at the top of this file. & pause & exit /b)
echo Using Blender: "%BL%"
echo Engine: %ENGINE%, samples: %SAMPLES%
python build.py || (pause & exit /b)
if not exist data\frames.json (
  where node >nul 2>nul || (echo Node.js is missing. & pause & exit /b)
  if not exist node_modules\playwright call npm i playwright@1.49.1
  echo Exporting characters and cameras... & node export.mjs data
)
echo Step 1/2: rendering frames 0-%LAST%. Safe to stop and re-run: it resumes where it left off.
"%BL%" -b --python-exit-code 1 -P scene.py -- --data data --out frames --frames 0-%LAST% --engine %ENGINE% --samples %SAMPLES% --resume
if errorlevel 1 (echo. & echo RENDER STOPPED EARLY - screenshot the error above. Re-running this file resumes. & pause & exit /b)
if not exist frames\f%LAST%.jpg (echo. & echo RENDER STOPPED EARLY - screenshot the error above. Re-running this file resumes. & pause & exit /b)
if not exist Rendered mkdir Rendered
set "OUT=Rendered\%NAME%.mp4"
set /a N=1
:find
if not exist "%OUT%" goto go
set /a N+=1
set "OUT=Rendered\%NAME%_v%N%.mp4"
goto find
:go
echo Step 2/2: glow, captions and sound -^> %OUT%
if not exist fonts if exist ..\tools\fonts (set "FONTS=..\tools\fonts") else (set "FONTS=fonts")
if exist fonts set "FONTS=fonts"
ffmpeg -y -framerate 30 -i frames\f%%04d.jpg -i mix.wav -filter_complex "[0:v]format=gbrp,split[a][b];[b]curves=all='0/0 0.5/0 1/1',gblur=sigma=20[g];[a][g]blend=all_mode=screen:all_opacity=0.4,format=yuv420p,ass=captions.ass:fontsdir=%FONTS%[v]" -map "[v]" -map 1:a -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -shortest -movflags +faststart "%OUT%"
echo Done: %OUT%
pause
