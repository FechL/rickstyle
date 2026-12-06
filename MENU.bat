@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
where python >nul 2>nul || (echo Python belum terpasang. Pasang dari python.org lalu jalankan lagi. & pause & exit /b)
python series\_menu\menu.py
