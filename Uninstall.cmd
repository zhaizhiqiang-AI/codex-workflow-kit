@echo off
setlocal
chcp 65001 >nul
pushd "%~dp0" || exit /b 1
set "result=1"
py -3 -c "import sys,sqlite3;sys.exit(sys.version_info < (3,9))" >nul 2>&1
if not errorlevel 1 goto launcher
python -c "import sys,sqlite3;sys.exit(sys.version_info < (3,9))" >nul 2>&1
if not errorlevel 1 goto python
echo Please install Python 3.9+ including sqlite3 from https://www.python.org/downloads/
goto finish
:launcher
py -3 -I -X utf8 manage.py uninstall
set "result=%errorlevel%"
goto finish
:python
python -I -X utf8 manage.py uninstall
set "result=%errorlevel%"
:finish
popd
pause
exit /b %result%
