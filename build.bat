@echo off
REM Builds No More Workarounds with the shared build of KSP-Shared: Release\KSPFixNoMoreWorkarounds\, the folder to
REM copy into the GameData of KSP, and Release\KSPFixNoMoreWorkarounds.zip, the same folder zipped. KSPDIR names the
REM KSP install the DLL compiles against.
setlocal
cd /d "%~dp0"
set "MOD_CSPROJ=KSPFixNoMoreWorkarounds.csproj"
call "KSP-Shared\tools\build.bat"
exit /b %errorlevel%
