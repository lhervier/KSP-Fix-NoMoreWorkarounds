@echo off
REM Installs Release\KSPFixNoMoreWorkarounds.zip (build.bat first) into the GameData of KSPDIR, keeping the
REM PluginData of the install, the player's settings.cfg among it.
setlocal
cd /d "%~dp0"
set "MOD_NAME=KSPFixNoMoreWorkarounds"
call "KSP-Shared\tools\install.bat"
exit /b %errorlevel%
