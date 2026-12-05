@echo off
rem ============================================================================================================
rem  VOXEL ISOMETRIC  -  the one script. Double-click it.
rem
rem  Build, preview and render every item (fauna, flora ...), package it, copy the finished files out, approve, verify, set up: all
rem  from one menu (studio.py draws it), offline: no internet, no Claude. Press the key shown in [brackets].
rem    RENDER   B build .blend   L LOW previews   U ULTRA masters + loop   R rig + loops
rem    PUBLISH  P package (GIF, cards, stock JPEG, volume CSVs + Gumroad packs)   E export: copy chosen files to a folder (fallback: _temp)
rem    MANAGE   A approve   N new item   1 one animal, any step
rem    CHECK    D dashboard   F one animal's files   V verify
rem    TOOLS    T tools   O open a folder   S settings (every path and option, hotkeys)   H help   Q quit
rem  Every variable is set inside the menu (S); this PC's settings live in module\settings.json beside this file.
rem  The module folder holds everything this script reads besides the code: header.txt (the ASCII header, edit it),
rem  settings.json, options.json, python_path.txt. Delete a file there to forget it.
rem  Without the menu:  voxel.bat status | build | preview | final | package | rig | collect | approve | verify | set ...
rem                     voxel.bat <command> --help lists every option;  voxel.bat vf <anything> runs the engine.
rem  Guide: "Voxel Isometric - How to Use.md" in this folder.
rem ============================================================================================================
setlocal EnableExtensions
title Voxel Isometric
chcp 65001 >nul
set "PYTHONIOENCODING=utf-8"
cd /d "%~dp0"
set "DBL="
if "%~1"=="" echo %cmdcmdline% | find /i "/c" >nul && set "DBL=1"
if "%~1"=="" mode con: cols=100 lines=52 >nul 2>&1
for /f %%e in ('echo prompt $E^| cmd') do set "ESC=%%e"
set "OK=%ESC%[92m"
set "BAD=%ESC%[91m"
set "DIM=%ESC%[90m"
set "ORG=%ESC%[38;5;208m"
set "END=%ESC%[0m"

set "STUDIO=%~dp0..\_system\studio\scripts\studio.py"
if not exist "%STUDIO%" (
  echo  %BAD%[ !! ]%END% The studio script is missing ^(_system\studio\scripts\studio.py^).
  if defined DBL pause
  exit /b 1
)

rem ---- find Python with Pillow, openpyxl and PyMuPDF (module\python_path.txt remembers it; the menu's S > Paths too) ----
set "P="
if exist "module\python_path.txt" set /p P=<"module\python_path.txt"
if defined P set "P=%P:"=%"
if defined P if not exist "%P%" set "P="
if defined P ("%P%" -c "import PIL, openpyxl, fitz" >nul 2>&1 || set "P=")
if not defined P for /f "delims=" %%F in ('where python.exe 2^>nul') do if not defined P (
  "%%F" -c "import PIL, openpyxl, fitz" >nul 2>&1 && set "P=%%F"
)
if not defined P for %%V in (3.12 3.13 3.11 3.10) do if not defined P (
  for /f "delims=" %%F in ('py -%%V -c "import sys, PIL, openpyxl, fitz; print(sys.executable)" 2^>nul') do set "P=%%F"
)
if defined P goto have_python
set "Q="
for /f "delims=" %%F in ('where python.exe 2^>nul') do if not defined Q echo %%F| findstr /i /c:"\WindowsApps\" >nul || if not defined Q "%%F" -c "import sys" >nul 2>&1 && set "Q=%%F"
if not defined Q for /f "delims=" %%F in ('py -3 -c "import sys; print(sys.executable)" 2^>nul') do set "Q=%%F"
if defined Q goto python_without_packages
echo  %BAD%[ !! ]%END% No Python was found. Install Python 3.10+ from python.org ^(tick "Add python.exe to PATH"^), then run this again.
if defined DBL pause
exit /b 1
:python_without_packages
echo  %BAD%[ !! ]%END% Pillow, openpyxl and PyMuPDF are missing for %Q%
echo         %DIM%They lay the information cards and the registry. One-time download; renders stay offline.%END%
set "YN="
set /p YN=  Install them now? [Y/N]:
if /i not "%YN%"=="Y" goto no_install
"%Q%" -m pip install --user pillow openpyxl pymupdf
"%Q%" -c "import PIL, openpyxl, fitz" >nul 2>&1 && set "P=%Q%"
if defined P goto have_python
echo.
echo  %BAD%[ !! ]%END% The install did not work ^(see above^).
if defined DBL pause
exit /b 1
:no_install
echo  %DIM%Then run: "%Q%" -m pip install pillow openpyxl pymupdf   and open this again.%END%
if defined DBL pause
exit /b 1
:have_python
if not exist "module" mkdir "module"
> "module\python_path.txt" echo %P%

rem ---- run (Blender and the animals folder are found by the program: settings, then this PC's usual places) ----------
if "%~1"=="" echo  %ORG%Starting...%END%
"%P%" -X utf8 "%STUDIO%" %*
set "RC=%errorlevel%"
if not "%RC%"=="0" (
  echo.
  echo  %BAD%[ !! ]%END% Stopped with code %RC% ^(see above^).
  if defined DBL pause
  endlocal & exit /b %RC%
)
endlocal
