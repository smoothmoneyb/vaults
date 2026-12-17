@echo off
setlocal EnableExtensions
title Install Browser Ctrl+F into Hermes
rem --------------------------------------------------------------------------
rem  Adds Browser Ctrl+F (find in page) to your everyday Hermes app.
rem   1. Checks that Hermes is closed and on the version this patch was made for.
rem   2. Puts the change on its own git branch (local/browser-ctrl-f) in the
rem      Hermes source folder. Only desktop-app files change; the background
rem      engine, settings and chats are not touched.
rem   3. Rebuilds the app with Hermes's own command: hermes desktop --build-only
rem   4. Reopens Hermes.
rem  Safe to run again (it re-applies the current patch). Undo with
rem  Remove-Browser-CtrlF.cmd. Full notes: the browser-ctrl-f-patch skill.
rem  BF_TARGET (other source folder) and BF_DRYRUN (no build/launch) exist
rem  only for testing this script.
rem --------------------------------------------------------------------------
if not defined BF_TARGET set "BF_TARGET=C:\Users\Hermes\AppData\Local\hermes\hermes-agent"
set "AGENT=%BF_TARGET%"
set "BRANCH=local/browser-ctrl-f"
set "PATCH=%~dp0browser-find-in-page.patch"
if not exist "%PATCH%" set "PATCH=%~dp0..\assets\browser-find-in-page.patch"
set "HERMES_EXE=%AGENT%\.hermes\bin\hermes.exe"
set "APP_EXE=%AGENT%\apps\desktop\release\win-unpacked\Hermes.exe"

echo.
echo  Installing Browser Ctrl+F into your Hermes app
echo  ==============================================
echo.

if not exist "%PATCH%" set "MSG=The patch file (browser-find-in-page.patch) is missing next to this script." & goto :fail
if not exist "%AGENT%\.git" set "MSG=The Hermes source folder was not found: %AGENT%" & goto :fail

set "BASE="
for /f "tokens=2" %%B in ('findstr /b /c:"base-commit:" "%PATCH%"') do set "BASE=%%B"
if not defined BASE set "MSG=The patch file does not say which Hermes version it was made for." & goto :fail

if defined BF_DRYRUN goto :app_closed
powershell -NoProfile -NonInteractive -Command "if (Get-Process -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $env:APP_EXE }) { exit 1 }"
if errorlevel 1 set "MSG=Hermes is still open. Close it first - if it is in the system tray near the clock, right-click its icon and choose Quit - then run this again." & goto :fail
:app_closed

set "DIRTY="
for /f "delims=" %%L in ('git -C "%AGENT%" status --porcelain --untracked-files^=no') do set "DIRTY=1"
if defined DIRTY set "MSG=The Hermes source folder has unsaved edits, so nothing was changed. Ask Hermes to look at it (mention Browser Ctrl+F)." & goto :fail

set "CUR="
for /f %%C in ('git -C "%AGENT%" branch --show-current') do set "CUR=%%C"
set "HEADSHA="
for /f %%H in ('git -C "%AGENT%" rev-parse HEAD') do set "HEADSHA=%%H"

if /i not "%CUR%"=="%BRANCH%" goto :check_version
rem Already installed: start again from the base so the current patch is used.
set "PARENT="
for /f %%P in ('git -C "%AGENT%" rev-parse HEAD~1') do set "PARENT=%%P"
if /i not "%PARENT%"=="%BASE%" goto :wrong_version
echo  Browser Ctrl+F was already installed; re-applying the current version.
git -C "%AGENT%" switch -q --detach %BASE%
if errorlevel 1 set "MSG=git could not switch the source folder back to its base version." & goto :fail
goto :apply

:check_version
if /i not "%HEADSHA%"=="%BASE%" goto :wrong_version

:apply
echo  [1/3] Adding the change to the Hermes source folder...
git -C "%AGENT%" switch -q -C %BRANCH%
if errorlevel 1 set "MSG=git could not create the %BRANCH% branch. Nothing was changed." & goto :fail
git -C "%AGENT%" -c user.name="Hermes Agent" -c user.email="hermes@localhost" am -q --no-verify "%PATCH%"
if errorlevel 1 goto :apply_failed

set "OUTSIDE="
for /f "delims=" %%F in ('git -C "%AGENT%" diff --name-only %BASE% HEAD') do call :check_path "%%F"
if defined OUTSIDE goto :outside

if defined BF_DRYRUN echo  DRY RUN: source folder updated; skipping the rebuild and launch. & goto :done

echo  [2/3] Rebuilding the Hermes app with its own build command.
echo        This usually takes a few minutes; lots of text scrolling by is normal.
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
echo  Done. Browser Ctrl+F is installed. This window closes in 15 seconds.
timeout /t 15 >nul
exit /b 0

:check_path
set "P=%~1"
if /i not "%P:~0,13%"=="apps/desktop/" set "OUTSIDE=%P%"
exit /b 0

:wrong_version
echo  This patch was made for a different Hermes version than the one installed
echo  (most likely Hermes was updated). Nothing was changed.
echo  Ask Hermes: "Browser Ctrl+F needs reapplying after a Hermes update."
goto :pause_fail

:apply_failed
git -C "%AGENT%" am --abort >nul 2>&1
git -C "%AGENT%" switch -q --detach %BASE%
echo  The patch did not apply cleanly, so the source folder was put back as it was.
echo  Nothing else was changed. Ask Hermes to look at it (mention Browser Ctrl+F).
goto :pause_fail

:outside
git -C "%AGENT%" switch -q --detach %BASE%
echo  Safety stop: the patch changes a file outside the desktop app (%OUTSIDE%).
echo  The source folder was put back as it was. Nothing else was changed.
goto :pause_fail

:build_failed
git -C "%AGENT%" switch -q --detach %BASE%
echo.
echo  The rebuild failed (code %RC%), so the source folder was put back as it was.
echo  Your Hermes app should open exactly as before. Opening it now...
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
