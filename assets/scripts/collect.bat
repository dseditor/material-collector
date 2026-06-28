@echo off
REM ============================================================
REM collect.bat - Theme-based material collector (gallery-dl)
REM ALL ENGLISH ONLY (Windows CMD CP950 safe).
REM
REM Usage:
REM   collect.bat "<theme>" "<url>" [maxItems] [minWidth]
REM
REM Example:
REM   collect.bat "pour-over-coffee" "https://www.flickr.com/search/?text=pour%%20over%%20coffee" 40 1920
REM
REM Verified free sources (no login): Pinterest, Flickr, ArtStation, Wallhaven.
REM Blocked by anti-bot (use official API instead): Unsplash, Pexels.
REM
REM Notes:
REM   - Always simulates first, then asks before real download.
REM   - Edit ROOT below to change the materials base directory.
REM ============================================================

setlocal

set "ROOT=F:/materials"

if "%~1"=="" (
  echo [ERROR] Missing theme name.
  echo Usage: collect.bat "theme" "url" [maxItems] [minWidth]
  exit /b 1
)
if "%~2"=="" (
  echo [ERROR] Missing URL.
  echo Usage: collect.bat "theme" "url" [maxItems] [minWidth]
  exit /b 1
)

set "THEME=%~1"
set "URL=%~2"
set "MAXITEMS=%~3"
set "MINWIDTH=%~4"

if "%MAXITEMS%"=="" set "MAXITEMS=60"
if "%MINWIDTH%"=="" set "MINWIDTH=0"

set "DEST=%ROOT%/%THEME%"
set "ARCHIVE=%DEST%/.archive.sqlite3"
set "FILTER=width>=%MINWIDTH%"

echo.
echo === Material Collector ===
echo Theme    : %THEME%
echo URL      : %URL%
echo Dest     : %DEST%
echo Max items: %MAXITEMS%
echo Filter   : %FILTER%
echo.

echo [STEP 1] Simulating (no files written)...
gallery-dl --simulate --range "1-%MAXITEMS%" --filter "%FILTER%" "%URL%"
if errorlevel 1 (
  echo [ERROR] Simulation failed. Check URL / login / filter.
  exit /b 1
)

echo.
set /p CONFIRM="Proceed with real download? (y/N): "
if /i not "%CONFIRM%"=="y" (
  echo Cancelled.
  exit /b 0
)

echo [STEP 2] Downloading...
gallery-dl -D "%DEST%" --filename "{category}_{id}.{extension}" --download-archive "%ARCHIVE%" --filter "%FILTER%" --range "1-%MAXITEMS%" --sleep-request 1.5 "%URL%"

echo.
echo [DONE] Files saved to: %DEST%
echo Next: python build_catalog.py "%DEST%"

endlocal
