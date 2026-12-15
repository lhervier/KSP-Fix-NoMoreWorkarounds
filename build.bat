@echo off
REM Compiles GameData\KSPFixNoMoreWorkarounds\KSPFixNoMoreWorkarounds.dll. Installing is up to you: copy the
REM GameData\KSPFixNoMoreWorkarounds folder into the GameData of KSP.
setlocal
cd /d "%~dp0"

if not defined KSPDIR (
    echo ERROR: KSPDIR is not set. Point it at your KSP install folder.
    exit /b 1
)

dotnet build KSPFixNoMoreWorkarounds.csproj -c Release -p:KSPDIR="%KSPDIR%"
if errorlevel 1 exit /b 1

REM The texts of the part action windows and messages: Localization\<lang>.properties, merged with the keys of
REM KSP-Shared and written as GameData\KSPFixNoMoreWorkarounds\Localization\<lang>.cfg, every key prefixed with
REM #LOC_KSPFixNoMoreWorkarounds_. The script consumes the .properties of the folder it writes to: copies, here.
set "LOC=GameData\KSPFixNoMoreWorkarounds\Localization"
if exist "%LOC%" rmdir /s /q "%LOC%"
mkdir "%LOC%"
copy /y "Localization\*.properties" "%LOC%\" >nul
if errorlevel 1 exit /b 1
powershell -NoProfile -ExecutionPolicy Bypass -File "KSP-Shared\tools\gen-localization.ps1" -ModName KSPFixNoMoreWorkarounds -SharedDir "KSP-Shared\Localization" -StageDir "%LOC%"
exit /b %errorlevel%
