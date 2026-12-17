@echo off
setlocal EnableExtensions
title Remove Browser Ctrl+F from Hermes
rem --------------------------------------------------------------------------
rem  Puts your everyday Hermes app back to the official version.
rem   1. Checks that Hermes is closed and that Browser Ctrl+F is installed.
rem   2. Switches the Hermes source folder back to the official release the
rem      local/browser-ctrl-f branch was built on. The branch itself is kept.
rem   3. Rebuilds the app with Hermes's own command and reopens it.
rem  (Installing any Hermes update also removes Browser Ctrl+F by itself.)
rem  BF_TARGET and BF_DRYRUN exist only for testing this script.
rem --------------------------------------------------------------------------
if not defined BF_TARGET set "BF_TARGET=C:\Users\Hermes\AppData\Local\hermes\hermes-agent"
set "AGENT=%BF_TARGET%"
set "BRANCH=local/browser-ctrl-f"
set "HERMES_EXE=%AGENT%\.hermes\bin\hermes.exe"
set "APP_EXE=%AGENT%\apps\desktop\release\win-unpacked\Hermes.exe"

echo.
echo  Removing Browser Ctrl+F from your Hermes app
echo  ============================================
echo.

if not exist "%AGENT%\.git" set "MSG=The Hermes source folder was not found: %AGENT%" & goto :fail

if defined BF_DRYRUN goto :app_closed
powershell -NoProfile -NonInteractive -Command "if (Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $env:APP_EXE }) { exit 1 }"
if errorlevel 1 set "MSG=Hermes is still open. Close it first - if it is in the system tray near the clock, right-click its icon and choose Quit - then run this again." & goto :fail
:app_closed

set "CUR="
for /f %%C in ('git -C "%AGENT%" branch --show-current') do set "CUR=%%C"
if /i not "%CUR%"=="%BRANCH%" set "MSG=Browser Ctrl+F is not installed (the source folder is not on %BRANCH%). Nothing to do." & goto :fail

set "DIRTY="
for /f "delims=" %%L in ('git -C "%AGENT%" status --porcelain --untracked-files^=no') do set "DIRTY=1"
if defined DIRTY set "MSG=The Hermes source folder has unsaved edits, so nothing was changed. Ask Hermes to look at it (mention Browser Ctrl+F)." & goto :fail

set "BASE="
for /f %%P in ('git -C "%AGENT%" rev-parse HEAD~1') do set "BASE=%%P"
if not defined BASE set "MSG=Could not find the official version under the branch. Nothing was changed." & goto :fail

echo  [1/3] Switching the source folder back to the official version...
git -C "%AGENT%" switch -q --detach %BASE%
if errorlevel 1 set "MSG=git could not switch the source folder. Nothing was changed." & goto :fail

if defined BF_DRYRUN echo  DRY RUN: source folder switched back; skipping the rebuild and launch. & goto :done

echo  [2/3] Rebuilding the Hermes app. This usually takes a few minutes.
echo.
pushd "%AGENT%"
"%HERMES_EXE%" desktop --build-only
set "RC=%ERRORLEVEL%"
popd
if not "%RC%"=="0" goto :build_failed

echo.
echo  [3/3] Opening Hermes...
start "" "%APP_EXE%"
echo.
echo  Done. Hermes is back to the official version. This window closes in 15 seconds.
timeout /t 15 >nul
exit /b 0

:build_failed
git -C "%AGENT%" switch -q %BRANCH%
echo.
echo  The rebuild failed (code %RC%), so the source folder was put back on
echo  %BRANCH% to match the app you already have. Opening Hermes as it was...
if exist "%APP_EXE%" start "" "%APP_EXE%"
goto :pause_fail

:fail
echo  %MSG%
goto :pause_fail

:pause_fail
echo.
if not defined BF_DRYRUN pause
exit /b 1

:done
exit /b 0
