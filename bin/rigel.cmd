@echo off
setlocal
if defined RIGEL_PYTHON goto configured

py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>&1
if not errorlevel 1 goto python_launcher

python -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>&1
if not errorlevel 1 goto python

python3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>&1
if not errorlevel 1 goto python3

echo Rigel requires Python 3.11 or newer. Set RIGEL_PYTHON to its executable. 1>&2
exit /b 2

:configured
"%RIGEL_PYTHON%" "%~dp0rigel.py" %*
exit /b %errorlevel%

:python_launcher
py -3 "%~dp0rigel.py" %*
exit /b %errorlevel%

:python
python "%~dp0rigel.py" %*
exit /b %errorlevel%

:python3
python3 "%~dp0rigel.py" %*
exit /b %errorlevel%
